
# Hospital Management System (HMS)

A comprehensive Hospital Management System built with Python and FastAPI to streamline hospital operations, manage patient records, doctors, departments, appointments, laboratory services, pharmacy inventory, billing, and administrative reports.

The system provides RESTful APIs with JWT-based authentication and role-based access control to ensure secure and efficient healthcare management.

---

## Project Overview

The Hospital Management System is designed to digitize and simplify daily hospital operations through a centralized backend application.

### Key Objectives

- Centralized hospital data management.
- Secure API authentication using JWT.
- Role-based authorization.
- Patient registration and management.
- Doctor and department management.
- Appointment scheduling.
- Laboratory test and report management.
- Pharmacy and inventory management.
- Invoice generation and payment tracking.
- Hospital reports and analytics.

---

## Features

### 1. Authentication & Authorization
- User registration and login.
- JWT-based authentication.
- Token verification and expiration validation.
- Role-based access control.
- Admin-level access permissions.

### 2. Patient Management
- Register new patients.
- Retrieve all patients.
- Get patient details by ID.
- Update patient information.
- Delete patient records.
- Reactivate patients.
- Search patients by ID, name, or phone number.

### 3. Doctor & Department Management
- Create and manage doctors.
- Retrieve doctor details.
- Update doctor information.
- Add and retrieve departments.
- Update and delete departments.
- Assign departments to doctors.
- Search doctors by department and specialization.
- Retrieve doctor availability.

### 4. Doctor Availability Management
- Add doctor availability.
- Retrieve all availability records.
- Get availability by doctor ID.
- Update availability.
- Delete availability.

### 5. Appointment Management
- Book patient appointments.
- Retrieve all appointments.
- Get appointment details.
- Reschedule appointments.
- Cancel appointments.
- Filter appointments by patient, doctor, date, and status.

### 6. Laboratory Management
- Retrieve laboratory orders.
- Retrieve laboratory tests.
- Create laboratory test requests.
- Update laboratory orders.
- Track laboratory order status.
- Retrieve laboratory results.
- Upload laboratory reports.

### 7. Pharmacy & Inventory Management
- Add new medicines.
- Retrieve all medicines.
- Search medicines by name.
- Update medicine information.
- Monitor low-stock medicines.
- Track medicine expiry status.
- Record stock additions and deductions.

### 8. Invoice & Billing Management
- Generate patient invoices.
- Retrieve all invoices.
- Search invoices by patient ID or invoice ID.
- Add additional service charges.
- Update invoices.
- Process bill payments.
- Track bill details.
- Calculate outstanding amounts.
- Generate payment receipts.

### 9. Reports & Analytics
- Total patient reports.
- Doctor and department reports.
- Appointment summaries.
- Revenue and outstanding reports.
- Low-stock and near-expiry reports.
- Laboratory test summaries.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| FastAPI | REST API Development |
| Pydantic | Data Validation |
| Python-JOSE | JWT Token Management |
| HTTPBearer | Bearer Token Authentication |
| Uvicorn | ASGI Server |
| SQL Database | Data Persistence |

---

## Project Structure

```text
Hospital-Management-System/
│
├── main.py
│
├── auth/
│   └── authentication.py
│
├── dependencies/
│   └── auth.py
│
├── patient/
├── doctor/
├── appointment/
├── availability/
├── laboratory/
├── pharmacy/
├── invoice/
├── reports/
│
├── models/
├── schemas/
├── database/
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

Note: Adjust the structure according to your actual project files.

---

## Installation & Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or higher
- pip
- Git
- A supported SQL database

### Step 1: Clone Repository

```bash
git clone YOUR_REPOSITORY_URL
```

```bash
cd Hospital-Management-System
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

```env
SECRET_KEY=your_secure_secret_key
ALGORITHM=HS256
DATABASE_URL=your_database_connection_string
```

Never commit your `.env` file or secret keys to GitHub.

### Step 5: Run Application

```bash
uvicorn main:app --reload
```

The application will start at:

http://127.0.0.1:8000

---

## API Documentation

FastAPI automatically generates interactive API documentation.

| Documentation | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |

---

## Authentication & Security

The system uses JWT (JSON Web Token) authentication with HTTP Bearer security.

### Login Endpoint

**POST** `/auth/login`

Example request:

```json
{
    "email": "admin@example.com",
    "password": "your_password"
}
```

After successful authentication, the API returns an authentication token.

### Authorization Header

Include the token in protected API requests.

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Role-Based Access Control

The system uses reusable FastAPI dependencies to restrict access according to user roles.

Example:

```python
from fastapi import Depends
from dependencies.auth import require_roles

@router.get("/admin")
def admin_dashboard(
    current_user: dict = Depends(require_roles("Admin"))
):
    return {"message": "Welcome Admin"}
```

Admin users are automatically allowed by the current authorization implementation.

---

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/signup` | Register a new user |
| POST | `/auth/login` | Login user |

### Patient Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/pateint/patient` | Get all patients |
| GET | `/pateint/` | Get patient by ID |
| POST | `/pateint/` | Register patient |
| PUT | `/pateint/` | Update patient |
| DELETE | `/pateint/` | Delete patient |
| PATCH | `/pateint/{patient_id}/reactivate` | Reactivate patient |
| GET | `/pateint/search` | Search patients |

### Doctor & Department Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/doctor/all-doctor` | Get all doctors |
| GET | `/doctor/` | Get doctor by ID |
| POST | `/doctor/` | Create doctor |
| PUT | `/doctor/` | Update doctor |
| POST | `/doctor/{add doctor}` | Add department |
| GET | `/doctor/doctor-availability` | Get doctor availability |
| GET | `/doctor/retreive-doctordepartment-specialization` | Search doctors |
| GET | `/doctor/departments` | Get all departments |
| GET | `/doctor/{dept_by_id}` | Get department by ID |
| PUT | `/doctor/update-by-id` | Update department |
| DELETE | `/doctor/delete-by-id` | Delete department |
| PUT | `/doctor/assign-department` | Assign department to doctor |

### Doctor Availability

| Method | Endpoint | Description |
|---|---|---|
| GET | `/availability/` | Get all availability |
| POST | `/availability/` | Add availability |
| GET | `/availability/doctor/{doctor_id}` | Get doctor availability |
| PUT | `/availability/{availability_id}` | Update availability |
| DELETE | `/availability/{availability_id}` | Delete availability |

### Appointment Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/appointment/all-appointment` | Get all appointments |
| GET | `/appointment/` | Get appointment details |
| POST | `/appointment/` | Book appointment |
| PUT | `/appointment/` | Reschedule or cancel appointment |
| GET | `/appointment/get-appointment-details` | Retrieve appointments |

### Laboratory Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/Lab/all-lab-order` | Get all lab orders |
| GET | `/Lab/all-lab-test` | Get all lab tests |
| POST | `/Lab/` | Create lab test request |
| PUT | `/Lab/` | Update lab order |
| GET | `/Lab/{order_id}/status` | Get order status |
| GET | `/Lab/lab-result` | Get lab results |
| POST | `/Lab/report` | Upload lab report |

### Pharmacy & Inventory Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/med/all-medicine` | Get all medicines |
| POST | `/med/` | Add medicine |
| PUT | `/med/` | Update medicine |
| GET | `/med/` | Search medicine |
| GET | `/med/low-stock` | Get low-stock medicines |
| GET | `/med/expiry-status` | Get medicine expiry status |
| POST | `/med/stock-movement` | Record stock movement |

### Invoice & Billing Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/invoice/all-invoices` | Get all invoices |
| POST | `/invoice/` | Generate patient invoice |
| GET | `/invoice/` | Retrieve invoices |
| POST | `/invoice/add-other-charges` | Add additional charges |
| PUT | `/invoice/update/{bill_id}` | Update invoice |
| PUT | `/invoice/{bill_id}/pay` | Process payment |
| GET | `/invoice/track-bill` | Track bill details |
| GET | `/invoice/outsatndig-amount` | Get outstanding amount |
| GET | `/invoice/generate-receipt` | Generate receipt |

### Reports & Analytics

| Method | Endpoint | Description |
|---|---|---|
| GET | `/reports/total-patients` | Total patient report |
| GET | `/reports/-calculate-doctor-department` | Doctor and department report |
| GET | `/reports/appointment-summary` | Appointment summary |
| GET | `/reports/revenue-outstanding` | Revenue and outstanding report |
| GET | `/reports/low-stock-near-expiry` | Inventory report |
| GET | `/reports/lab-test-summary` | Laboratory summary |

---

## Testing

You can test the APIs using:

- Swagger UI
- Postman
- Pytest
- FastAPI TestClient

### Recommended Testing Areas

- User registration and login.
- JWT authentication and token expiration.
- Role-based permissions.
- Patient CRUD operations.
- Doctor and department management.
- Appointment booking and cancellation.
- Laboratory order processing.
- Medicine inventory management.
- Invoice generation and payment.
- Reports and analytics.

---

## Security Considerations

- Use strong secret keys for JWT authentication.
- Store credentials in environment variables.
- Never store passwords in plain text.
- Use secure password hashing.
- Validate all incoming request data.
- Apply role-based access control.
- Use HTTPS in production.
- Implement appropriate database permissions.
- Protect sensitive patient information.

---

## Future Enhancements

- Email and SMS appointment notifications.
- Online appointment scheduling.
- Advanced dashboard and analytics.
- PDF invoice and medical report generation.
- Patient medical history tracking.
- Automated inventory alerts.
- Audit logs and activity tracking.
- Docker-based deployment.
- Automated unit and integration testing.

---

## Contribution Guidelines

Contributions and improvements are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Implement your changes.
4. Test your code.
5. Commit your changes.
6. Submit a pull request.

---

## License

This project is intended for educational and software development purposes.

Add an appropriate open-source license before distributing the project publicly.

---

## Support

If you find this project useful, consider giving it a star on GitHub.

**Hospital Management System — Simplifying Healthcare Management Through Technology.**
