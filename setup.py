#!/usr/bin/env python3
"""
Setup script for Healthcare CRM
Initializes database and creates sample data
"""

from app import app, db, bcrypt
from models import User, Patient, Doctor, Lead
from datetime import datetime, date

def create_admin_user():
    """Create admin user if it doesn't exist"""
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(
            username='admin',
            email='admin@healthcare.com',
            password_hash=bcrypt.generate_password_hash('admin').decode('utf-8'),
            first_name='Admin',
            last_name='User',
            role='admin',
            phone='1234567890'
        )
        db.session.add(admin)
        print("✓ Admin user created (username: admin, password: admin)")
    else:
        print("✓ Admin user already exists")

def create_sample_doctors():
    """Create sample doctors"""
    doctors_data = [
        {
            'doctor_id': 'D001',
            'first_name': 'John',
            'last_name': 'Smith',
            'email': 'john.smith@healthcare.com',
            'phone': '1234567890',
            'specialization': 'Cardiology',
            'qualification': 'MBBS, MD (Cardiology)',
            'experience_years': 15,
            'consultation_fee': 500.0
        },
        {
            'doctor_id': 'D002',
            'first_name': 'Sarah',
            'last_name': 'Johnson',
            'email': 'sarah.johnson@healthcare.com',
            'phone': '1234567891',
            'specialization': 'Pediatrics',
            'qualification': 'MBBS, MD (Pediatrics)',
            'experience_years': 12,
            'consultation_fee': 400.0
        },
        {
            'doctor_id': 'D003',
            'first_name': 'Michael',
            'last_name': 'Brown',
            'email': 'michael.brown@healthcare.com',
            'phone': '1234567892',
            'specialization': 'Orthopedics',
            'qualification': 'MBBS, MS (Orthopedics)',
            'experience_years': 18,
            'consultation_fee': 600.0
        }
    ]
    
    for doctor_data in doctors_data:
        doctor = Doctor.query.filter_by(doctor_id=doctor_data['doctor_id']).first()
        if not doctor:
            doctor = Doctor(**doctor_data)
            db.session.add(doctor)
    
    db.session.commit()
    print("✓ Sample doctors created")

def create_sample_patients():
    """Create sample patients"""
    patients_data = [
        {
            'patient_id': 'P001',
            'first_name': 'Alice',
            'last_name': 'Wilson',
            'email': 'alice.wilson@email.com',
            'phone': '9876543210',
            'date_of_birth': date(1985, 5, 15),
            'gender': 'Female',
            'address': '123 Main St, City, State 12345',
            'emergency_contact': '9876543211',
            'emergency_contact_name': 'Bob Wilson',
            'blood_group': 'A+',
            'medical_history': 'Hypertension, Diabetes',
            'allergies': 'Penicillin'
        },
        {
            'patient_id': 'P002',
            'first_name': 'David',
            'last_name': 'Miller',
            'email': 'david.miller@email.com',
            'phone': '9876543212',
            'date_of_birth': date(1990, 8, 22),
            'gender': 'Male',
            'address': '456 Oak Ave, City, State 12345',
            'emergency_contact': '9876543213',
            'emergency_contact_name': 'Emma Miller',
            'blood_group': 'O+',
            'medical_history': 'Asthma',
            'allergies': 'None'
        },
        {
            'patient_id': 'P003',
            'first_name': 'Emma',
            'last_name': 'Davis',
            'email': 'emma.davis@email.com',
            'phone': '9876543214',
            'date_of_birth': date(1978, 12, 10),
            'gender': 'Female',
            'address': '789 Pine Rd, City, State 12345',
            'emergency_contact': '9876543215',
            'emergency_contact_name': 'James Davis',
            'blood_group': 'B+',
            'medical_history': 'None',
            'allergies': 'Sulfa drugs'
        }
    ]
    
    for patient_data in patients_data:
        patient = Patient.query.filter_by(patient_id=patient_data['patient_id']).first()
        if not patient:
            patient = Patient(**patient_data)
            db.session.add(patient)
    
    db.session.commit()
    print("✓ Sample patients created")

def create_sample_leads():
    """Create sample leads"""
    leads_data = [
        {
            'lead_id': 'L001',
            'first_name': 'Robert',
            'last_name': 'Taylor',
            'email': 'robert.taylor@email.com',
            'phone': '9876543216',
            'source': 'web',
            'inquiry_type': 'General Consultation',
            'notes': 'Interested in cardiology consultation',
            'status': 'new'
        },
        {
            'lead_id': 'L002',
            'first_name': 'Lisa',
            'last_name': 'Anderson',
            'email': 'lisa.anderson@email.com',
            'phone': '9876543217',
            'source': 'call',
            'inquiry_type': 'Pediatric Consultation',
            'notes': 'Looking for pediatrician for child',
            'status': 'contacted'
        },
        {
            'lead_id': 'L003',
            'first_name': 'James',
            'last_name': 'White',
            'email': 'james.white@email.com',
            'phone': '9876543218',
            'source': 'walk_in',
            'inquiry_type': 'Orthopedic Consultation',
            'notes': 'Walk-in inquiry for knee pain',
            'status': 'qualified'
        }
    ]
    
    for lead_data in leads_data:
        lead = Lead.query.filter_by(lead_id=lead_data['lead_id']).first()
        if not lead:
            lead = Lead(**lead_data)
            db.session.add(lead)
    
    db.session.commit()
    print("✓ Sample leads created")

def main():
    """Main setup function"""
    print("Setting up Healthcare CRM...")
    
    with app.app_context():
        # Create database tables
        db.create_all()
        print("✓ Database tables created")
        
        # Create admin user
        create_admin_user()
        
        # Create sample data
        create_sample_doctors()
        create_sample_patients()
        create_sample_leads()
        
        print("\n🎉 Setup completed successfully!")
        print("\nYou can now run the application with:")
        print("python app.py")
        print("\nLogin credentials:")
        print("Username: admin")
        print("Password: admin")

if __name__ == '__main__':
    main() 