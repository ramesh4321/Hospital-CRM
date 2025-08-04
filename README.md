# Healthcare CRM System

A comprehensive web-based Customer Relationship Management (CRM) system designed specifically for healthcare facilities. Built with Python Flask and modern web technologies.

## 🏥 Features

### Core Modules

- **👥 Patient Master** - Complete patient profile management with medical history, documents, and contact information
- **📅 Appointment Scheduler** - Advanced appointment booking system with doctor availability tracking
- **💬 Patient Interaction Logs** - Track all patient communications (email, SMS, calls, notes)
- **📋 Lead Management** - Manage walk-ins, call inquiries, and web inquiries
- **🧑‍⚕️ Doctor Allocation** - Assign doctors to leads and existing patients
- **🏥 Admission Flow** - Track patient journey from inquiry to discharge
- **💳 Billing Overview** - Invoice management and payment tracking
- **📊 Dashboard & Reports** - Comprehensive analytics and reporting
- **🔔 Notifications** - Email/SMS alerts for appointments and follow-ups
- **🔐 Roles & Permissions** - Multi-level access control (Admin, Doctor, Nurse, Receptionist)

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   # If using git
   git clone <repository-url>
   cd CRM-P
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up the database and sample data**
   ```bash
   python setup.py
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and go to: `http://localhost:5000`
   - Login with:
     - Username: `admin`
     - Password: `admin`

## 📋 System Requirements

### Software Requirements
- Python 3.8+
- SQLite (included with Python)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Hardware Requirements
- Minimum 2GB RAM
- 1GB free disk space
- Internet connection for CDN resources

## 🏗️ Architecture

### Backend
- **Framework**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: Flask-Login with bcrypt password hashing
- **Email**: Flask-Mail for notifications

### Frontend
- **CSS Framework**: Bootstrap 5.3
- **Icons**: Font Awesome 6.4
- **JavaScript**: jQuery for enhanced interactions
- **Responsive Design**: Mobile-friendly interface

### Database Schema
The system uses the following main entities:
- Users (Staff members)
- Patients
- Doctors
- Appointments
- Leads
- Billing
- Patient Interactions
- Documents
- Admissions

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root with the following variables:

```env
SECRET_KEY=your-secret-key-here
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

### Email Configuration
To enable email notifications, configure your email settings in the `.env` file:
- `MAIL_USERNAME`: Your Gmail address
- `MAIL_PASSWORD`: Your Gmail app password

## 📊 Features in Detail

### Patient Management
- **Patient Registration**: Complete patient profiles with medical history
- **Search & Filter**: Advanced search functionality
- **Document Management**: Upload and manage patient documents
- **Medical History**: Track allergies, conditions, and treatments

### Appointment System
- **Smart Scheduling**: Check doctor availability automatically
- **Status Tracking**: Scheduled → Confirmed → Completed/Cancelled
- **Reminders**: Email/SMS notifications for upcoming appointments
- **Calendar View**: Visual appointment calendar

### Lead Management
- **Lead Capture**: Track inquiries from multiple sources
- **Lead Scoring**: Qualify leads based on criteria
- **Conversion Tracking**: Monitor lead-to-patient conversion
- **Follow-up System**: Automated follow-up reminders

### Billing & Payments
- **Invoice Generation**: Automatic invoice creation
- **Payment Tracking**: Monitor payment status
- **Payment Methods**: Support for multiple payment options
- **Financial Reports**: Revenue and payment analytics

### Reporting & Analytics
- **Dashboard**: Real-time statistics and KPIs
- **Patient Analytics**: Demographics and trends
- **Revenue Reports**: Financial performance metrics
- **Appointment Analytics**: Scheduling efficiency

## 🔐 Security Features

- **Password Hashing**: Bcrypt encryption for passwords
- **Session Management**: Secure user sessions
- **Role-based Access**: Different permissions for different roles
- **Input Validation**: Protection against malicious input
- **CSRF Protection**: Cross-site request forgery protection

## 🎨 User Interface

### Modern Design
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Intuitive Navigation**: Easy-to-use interface
- **Color-coded Status**: Visual status indicators
- **Interactive Elements**: Hover effects and animations

### Accessibility
- **Keyboard Navigation**: Full keyboard accessibility
- **Screen Reader Support**: ARIA labels and semantic HTML
- **High Contrast**: Readable color schemes
- **Font Scaling**: Responsive text sizing

## 📱 Mobile Responsiveness

The application is fully responsive and optimized for:
- Desktop computers
- Tablets
- Mobile phones
- Touch interfaces

## 🔄 Database Management

### Backup
```bash
# Backup the database
cp crm.db crm_backup.db
```

### Reset Database
```bash
# Remove existing database
rm crm.db

# Run setup again
python setup.py
```

## 🐛 Troubleshooting

### Common Issues

1. **Import Error**: Make sure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **Database Error**: Reset the database
   ```bash
   python setup.py
   ```

3. **Port Already in Use**: Change the port in `app.py`
   ```python
   app.run(debug=True, port=5001)
   ```

4. **Email Not Working**: Check your email configuration in `.env`

### Logs
Check the console output for error messages and debugging information.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the troubleshooting section
- Review the code comments
- Create an issue in the repository

## 🔮 Future Enhancements

Planned features for future versions:
- **API Integration**: RESTful API for mobile apps
- **Advanced Analytics**: Machine learning insights
- **Telemedicine**: Video consultation integration
- **Inventory Management**: Medical supplies tracking
- **Multi-language Support**: Internationalization
- **Advanced Reporting**: Custom report builder

---

**Built with ❤️ for healthcare professionals** 