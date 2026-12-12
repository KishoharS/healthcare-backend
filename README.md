# Healthcare Backend

REST API for managing patients, doctors and patient-doctor assignments.
Built with Django, Django REST Framework, PostgreSQL and JWT authentication.

## Setup

1. Create and activate a virtual environment:
   python3 -m venv venv && source venv/bin/activate
2. Install dependencies:
   pip install -r requirements.txt
3. Create a PostgreSQL database:
   createdb healthcare_db
4. Copy .env.example to .env and fill in the values.
5. Apply migrations and run the server:
   python manage.py migrate
   python manage.py runserver

## Environment variables

SECRET_KEY, DEBUG, DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT

## Authentication

Log in to get an access token, then send it on every request:
Authorization: Bearer <access_token>

## Endpoints

Auth
- POST /api/auth/register/  - register with name, email, password
- POST /api/auth/login/     - returns access and refresh tokens

Patients (login required, each user sees only their own patients)
- POST   /api/patients/
- GET    /api/patients/
- GET    /api/patients/<id>/
- PUT    /api/patients/<id>/
- DELETE /api/patients/<id>/

Doctors (login required)
- POST   /api/doctors/
- GET    /api/doctors/
- GET    /api/doctors/<id>/
- PUT    /api/doctors/<id>/
- DELETE /api/doctors/<id>/

Mappings (login required)
- POST   /api/mappings/            - assign a doctor to a patient
- GET    /api/mappings/            - all mappings for your patients
- GET    /api/mappings/<patient_id>/ - doctors assigned to that patient
- DELETE /api/mappings/<id>/       - remove a mapping (id is the mapping id)

## Design decisions

- Email is used as the username. Emails are stored in lowercase.
- Patients are private: a user can only see and change patients they created.
  Another user's patient returns 404.
- Doctors are shared: any logged-in user can view all doctors, but only the
  creator can edit or delete a doctor (403 otherwise).
- A doctor can only be assigned to a patient owned by the requesting user.
  The same patient-doctor pair cannot be assigned twice.
- /api/mappings/<number>/ means different things by method: GET treats the
  number as a patient id, DELETE treats it as a mapping id.
- Every endpoint requires authentication by default, except register and login.
