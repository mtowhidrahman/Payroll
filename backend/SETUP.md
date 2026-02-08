# Quick Setup Guide

## Prerequisites

1. PostgreSQL installed and running
2. Python 3.12+ with virtual environment

## Database Setup

1. Create PostgreSQL database:
```sql
CREATE DATABASE payroll_db;
```

Or use the provided script:
```bash
psql -U postgres -f setup_db.sql
```

## Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Activate virtual environment:
```bash
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Verify .env file exists with correct credentials:
```
DB_NAME=payroll_db
DB_USER=postgres
DB_PASSWORD=hrrittik7890
DB_HOST=localhost
DB_PORT=5432
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Create superuser (ADMIN):
```bash
python manage.py createsuperuser
# Use email as username
```

7. Run development server:
```bash
python manage.py runserver
```

## Testing the Setup

### 1. Test Login API

```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "your_password"}'
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "email": "admin@example.com",
    "full_name": "Admin User",
    "role": "ADMIN",
    "is_active": true,
    "created_at": "2025-02-02T00:00:00Z"
  }
}
```

### 2. Test Master Data API (with token)

```bash
curl -X GET http://localhost:8000/api/v1/master-data/grades/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 3. Test Admin Access

Only ADMIN can create/update:
```bash
# This will work for ADMIN
curl -X POST http://localhost:8000/api/v1/master-data/grades/ \
  -H "Authorization: Bearer ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "Grade A", "code": "G-A", "is_active": true}'

# This will fail for SUPERVISOR/EMPLOYEE (403 Forbidden)
curl -X POST http://localhost:8000/api/v1/master-data/grades/ \
  -H "Authorization: Bearer EMPLOYEE_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "Grade A", "code": "G-A", "is_active": true}'
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/login/` - Login
- `POST /api/v1/auth/token/refresh/` - Refresh token
- `GET /api/v1/auth/me/` - Current user

### Master Data
- `GET /api/v1/master-data/grades/` - List grades
- `POST /api/v1/master-data/grades/` - Create grade (ADMIN only)
- `GET /api/v1/master-data/grades/{id}/` - Get grade
- `PUT /api/v1/master-data/grades/{id}/` - Update grade (ADMIN only)
- `DELETE /api/v1/master-data/grades/{id}/` - Delete grade (ADMIN only)

Same endpoints for:
- `/api/v1/master-data/designations/`
- `/api/v1/master-data/locations/`
- `/api/v1/master-data/employment-types/`

## Next Steps

1. Create test users with different roles via Django admin
2. Test role-based access control
3. Start building Employee model
4. Implement payroll calculation services
