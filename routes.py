from flask import render_template, redirect, url_for, flash, request, jsonify, session
from flask_login import login_user, login_required, logout_user, current_user
from models import *
from extensions import db, bcrypt
from datetime import datetime, timedelta
import uuid
import os
from werkzeug.utils import secure_filename

def register_routes(app):
    # Authentication Routes
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        
        if request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            user = User.query.filter_by(username=username).first()
            
            if user and bcrypt.check_password_hash(user.password_hash, password):
                login_user(user)
                flash('Login successful!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid username or password', 'error')
        
        return render_template('login.html')

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('You have been logged out.', 'info')
        return redirect(url_for('login'))

    # Dashboard
    @app.route('/dashboard')
    @login_required
    def dashboard():
        # Get statistics for dashboard
        total_patients = Patient.query.count()
        total_doctors = Doctor.query.filter_by(is_active=True).count()
        today_appointments = Appointment.query.filter(
            Appointment.appointment_date == datetime.now().date()
        ).count()
        pending_leads = Lead.query.filter_by(status='new').count()
        
        # Recent appointments
        recent_appointments = Appointment.query.order_by(
            Appointment.appointment_date.desc()
        ).limit(5).all()
        
        # Upcoming appointments
        upcoming_appointments = Appointment.query.filter(
            Appointment.appointment_date >= datetime.now().date(),
            Appointment.status.in_(['scheduled', 'confirmed'])
        ).order_by(Appointment.appointment_date).limit(10).all()
        
        return render_template('dashboard.html',
                             total_patients=total_patients,
                             total_doctors=total_doctors,
                             today_appointments=today_appointments,
                             pending_leads=pending_leads,
                             recent_appointments=recent_appointments,
                             upcoming_appointments=upcoming_appointments)

    # Patient Management Routes
    @app.route('/patients')
    @login_required
    def patients():
        page = request.args.get('page', 1, type=int)
        search = request.args.get('search', '')
        
        query = Patient.query
        if search:
            query = query.filter(
                db.or_(
                    Patient.first_name.contains(search),
                    Patient.last_name.contains(search),
                    Patient.patient_id.contains(search),
                    Patient.phone.contains(search)
                )
            )
        
        patients = query.order_by(Patient.created_at.desc()).paginate(
            page=page, per_page=20, error_out=False
        )
        
        return render_template('patients/list.html', patients=patients, search=search)

    @app.route('/patients/new', methods=['GET', 'POST'])
    @login_required
    def new_patient():
        if request.method == 'POST':
            patient_id = f"P{datetime.now().strftime('%Y%m%d%H%M%S')}"
            
            patient = Patient(
                patient_id=patient_id,
                first_name=request.form.get('first_name'),
                last_name=request.form.get('last_name'),
                date_of_birth=datetime.strptime(request.form.get('date_of_birth'), '%Y-%m-%d'),
                gender=request.form.get('gender'),
                phone=request.form.get('phone'),
                email=request.form.get('email'),
                address=request.form.get('address'),
                emergency_contact=request.form.get('emergency_contact'),
                medical_history=request.form.get('medical_history'),
                allergies=request.form.get('allergies'),
                blood_group=request.form.get('blood_group')
            )
            
            db.session.add(patient)
            db.session.commit()
            flash('Patient added successfully!', 'success')
            return redirect(url_for('patients'))
        
        return render_template('patients/new.html')

    @app.route('/patients/<int:patient_id>')
    @login_required
    def patient_detail(patient_id):
        patient = Patient.query.get_or_404(patient_id)
        appointments = Appointment.query.filter_by(patient_id=patient_id).order_by(Appointment.appointment_date.desc()).all()
        interactions = PatientInteraction.query.filter_by(patient_id=patient_id).order_by(PatientInteraction.created_at.desc()).all()
        
        return render_template('patients/detail.html', 
                             patient=patient, 
                             appointments=appointments, 
                             interactions=interactions)

    @app.route('/patients/<int:patient_id>/edit', methods=['GET', 'POST'])
    @login_required
    def edit_patient(patient_id):
        patient = Patient.query.get_or_404(patient_id)
        
        if request.method == 'POST':
            patient.first_name = request.form.get('first_name')
            patient.last_name = request.form.get('last_name')
            patient.date_of_birth = datetime.strptime(request.form.get('date_of_birth'), '%Y-%m-%d')
            patient.gender = request.form.get('gender')
            patient.phone = request.form.get('phone')
            patient.email = request.form.get('email')
            patient.address = request.form.get('address')
            patient.emergency_contact = request.form.get('emergency_contact')
            patient.medical_history = request.form.get('medical_history')
            patient.allergies = request.form.get('allergies')
            patient.blood_group = request.form.get('blood_group')
            
            db.session.commit()
            flash('Patient updated successfully!', 'success')
            return redirect(url_for('patient_detail', patient_id=patient_id))
        
        return render_template('patients/edit.html', patient=patient)

    # Appointment Routes
    @app.route('/appointments')
    @login_required
    def appointments():
        page = request.args.get('page', 1, type=int)
        status_filter = request.args.get('status', '')
        date_filter = request.args.get('date', '')
        
        query = Appointment.query
        if status_filter:
            query = query.filter(Appointment.status == status_filter)
        if date_filter:
            query = query.filter(Appointment.appointment_date == datetime.strptime(date_filter, '%Y-%m-%d').date())
        
        appointments = query.order_by(Appointment.appointment_date.desc()).paginate(
            page=page, per_page=20, error_out=False
        )
        
        return render_template('appointments/list.html', appointments=appointments)

    @app.route('/appointments/new', methods=['GET', 'POST'])
    @login_required
    def new_appointment():
        if request.method == 'POST':
            appointment = Appointment(
                patient_id=request.form.get('patient_id'),
                doctor_id=request.form.get('doctor_id'),
                appointment_date=datetime.strptime(request.form.get('appointment_date'), '%Y-%m-%d'),
                appointment_time=request.form.get('appointment_time'),
                reason=request.form.get('reason'),
                status='scheduled',
                created_by=current_user.id
            )
            
            db.session.add(appointment)
            db.session.commit()
            flash('Appointment scheduled successfully!', 'success')
            return redirect(url_for('appointments'))
        
        patients = Patient.query.all()
        doctors = Doctor.query.filter_by(is_active=True).all()
        return render_template('appointments/new.html', patients=patients, doctors=doctors)

    @app.route('/appointments/<int:appointment_id>/update_status', methods=['POST'])
    @login_required
    def update_appointment_status(appointment_id):
        appointment = Appointment.query.get_or_404(appointment_id)
        new_status = request.form.get('status')
        
        if new_status in ['scheduled', 'confirmed', 'completed', 'cancelled']:
            appointment.status = new_status
            db.session.commit()
            flash('Appointment status updated!', 'success')
        
        return redirect(url_for('appointments'))

    # Lead Management Routes
    @app.route('/leads')
    @login_required
    def leads():
        page = request.args.get('page', 1, type=int)
        status_filter = request.args.get('status', '')
        source_filter = request.args.get('source', '')
        
        query = Lead.query
        if status_filter:
            query = query.filter(Lead.status == status_filter)
        if source_filter:
            query = query.filter(Lead.source == source_filter)
        
        leads = query.order_by(Lead.created_at.desc()).paginate(
            page=page, per_page=20, error_out=False
        )
        
        return render_template('leads/list.html', leads=leads)

    @app.route('/leads/new', methods=['GET', 'POST'])
    @login_required
    def new_lead():
        if request.method == 'POST':
            lead = Lead(
                first_name=request.form.get('first_name'),
                last_name=request.form.get('last_name'),
                phone=request.form.get('phone'),
                email=request.form.get('email'),
                source=request.form.get('source'),
                status='new',
                notes=request.form.get('notes'),
                created_by=current_user.id
            )
            
            db.session.add(lead)
            db.session.commit()
            flash('Lead added successfully!', 'success')
            return redirect(url_for('leads'))
        
        return render_template('leads/new.html')

    @app.route('/leads/<int:lead_id>/update_status', methods=['POST'])
    @login_required
    def update_lead_status(lead_id):
        lead = Lead.query.get_or_404(lead_id)
        new_status = request.form.get('status')
        
        if new_status in ['new', 'contacted', 'qualified', 'converted', 'lost']:
            lead.status = new_status
            db.session.commit()
            flash('Lead status updated!', 'success')
        
        return redirect(url_for('leads'))

    # Doctor Management Routes
    @app.route('/doctors')
    @login_required
    def doctors():
        doctors = Doctor.query.filter_by(is_active=True).all()
        return render_template('doctors/list.html', doctors=doctors)

    @app.route('/doctors/new', methods=['GET', 'POST'])
    @login_required
    def new_doctor():
        if request.method == 'POST':
            doctor = Doctor(
                first_name=request.form.get('first_name'),
                last_name=request.form.get('last_name'),
                specialization=request.form.get('specialization'),
                phone=request.form.get('phone'),
                email=request.form.get('email'),
                is_active=True
            )
            
            db.session.add(doctor)
            db.session.commit()
            flash('Doctor added successfully!', 'success')
            return redirect(url_for('doctors'))
        
        return render_template('doctors/new.html')

    # Billing Routes
    @app.route('/billing')
    @login_required
    def billing():
        page = request.args.get('page', 1, type=int)
        status_filter = request.args.get('status', '')
        
        query = Billing.query
        if status_filter:
            query = query.filter(Billing.status == status_filter)
        
        bills = query.order_by(Billing.created_at.desc()).paginate(
            page=page, per_page=20, error_out=False
        )
        
        return render_template('billing/list.html', bills=bills)

    @app.route('/billing/new', methods=['GET', 'POST'])
    @login_required
    def new_bill():
        if request.method == 'POST':
            bill = Billing(
                patient_id=request.form.get('patient_id'),
                amount=float(request.form.get('amount')),
                description=request.form.get('description'),
                status='pending',
                due_date=datetime.strptime(request.form.get('due_date'), '%Y-%m-%d'),
                created_by=current_user.id
            )
            
            db.session.add(bill)
            db.session.commit()
            flash('Bill created successfully!', 'success')
            return redirect(url_for('billing'))
        
        patients = Patient.query.all()
        return render_template('billing/new.html', patients=patients)

    @app.route('/billing/<int:bill_id>/update_payment', methods=['POST'])
    @login_required
    def update_payment(bill_id):
        bill = Billing.query.get_or_404(bill_id)
        payment_amount = float(request.form.get('payment_amount'))
        
        if payment_amount > 0:
            bill.paid_amount += payment_amount
            if bill.paid_amount >= bill.amount:
                bill.status = 'paid'
            else:
                bill.status = 'partial'
            
            db.session.commit()
            flash('Payment recorded successfully!', 'success')
        
        return redirect(url_for('billing'))

    # Reports Routes
    @app.route('/reports')
    @login_required
    def reports():
        # Patient statistics
        total_patients = Patient.query.count()
        new_patients_this_month = Patient.query.filter(
            Patient.created_at >= datetime.now().replace(day=1)
        ).count()
        
        # Appointment statistics
        total_appointments = Appointment.query.count()
        completed_appointments = Appointment.query.filter_by(status='completed').count()
        appointment_completion_rate = (completed_appointments / total_appointments * 100) if total_appointments > 0 else 0
        
        # Revenue statistics
        total_revenue = db.session.query(db.func.sum(Billing.amount)).scalar() or 0
        total_paid = db.session.query(db.func.sum(Billing.paid_amount)).scalar() or 0
        revenue_collection_rate = (total_paid / total_revenue * 100) if total_revenue > 0 else 0
        
        # Lead conversion statistics
        total_leads = Lead.query.count()
        converted_leads = Lead.query.filter_by(status='converted').count()
        lead_conversion_rate = (converted_leads / total_leads * 100) if total_leads > 0 else 0
        
        return render_template('reports/index.html',
                             total_patients=total_patients,
                             new_patients_this_month=new_patients_this_month,
                             total_appointments=total_appointments,
                             appointment_completion_rate=appointment_completion_rate,
                             total_revenue=total_revenue,
                             revenue_collection_rate=revenue_collection_rate,
                             total_leads=total_leads,
                             lead_conversion_rate=lead_conversion_rate)

    # API Routes for AJAX calls
    @app.route('/api/patients/search')
    @login_required
    def api_patients_search():
        search = request.args.get('q', '')
        patients = Patient.query.filter(
            db.or_(
                Patient.first_name.contains(search),
                Patient.last_name.contains(search),
                Patient.patient_id.contains(search)
            )
        ).limit(10).all()
        
        results = [{'id': p.id, 'text': f"{p.patient_id} - {p.first_name} {p.last_name}"} 
                  for p in patients]
        return jsonify(results)

    @app.route('/api/doctors/search')
    @login_required
    def api_doctors_search():
        search = request.args.get('q', '')
        doctors = Doctor.query.filter(
            db.or_(
                Doctor.first_name.contains(search),
                Doctor.last_name.contains(search),
                Doctor.specialization.contains(search)
            )
        ).filter_by(is_active=True).limit(10).all()
        
        results = [{'id': d.id, 'text': f"Dr. {d.first_name} {d.last_name} - {d.specialization}"} 
                  for d in doctors]
        return jsonify(results)

    @app.route('/api/appointments/doctor/<int:doctor_id>/date/<date>')
    @login_required
    def api_doctor_appointments(doctor_id, date):
        appointments = Appointment.query.filter_by(
            doctor_id=doctor_id,
            appointment_date=datetime.strptime(date, '%Y-%m-%d').date()
        ).all()
        
        results = [{'time': a.appointment_time, 'patient': f"{a.patient.first_name} {a.patient.last_name}"} 
                  for a in appointments]
        return jsonify(results) 