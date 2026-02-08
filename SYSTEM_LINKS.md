# Payroll System - Running Links

## 🚀 System is Running!

### Backend API Server
**URL**: http://localhost:8000

**API Endpoints**:
- Login: http://localhost:8000/api/v1/auth/login/
- Admin Panel: http://localhost:8000/admin/
- API Root: http://localhost:8000/api/v1/

### Frontend Application
**URL**: http://localhost:3000

**Pages**:
- Login: http://localhost:3000/login
- Admin Dashboard: http://localhost:3000/dashboard/admin
- Supervisor Dashboard: http://localhost:3000/dashboard/supervisor
- Employee Dashboard: http://localhost:3000/dashboard/employee
- Payroll Runs: http://localhost:3000/payroll/runs

## 🔐 Test Credentials

### Admin
- **Email**: admin@payroll.com
- **Password**: admin123
- **Access**: Full system access

### Supervisor 1
- **Email**: supervisor1@payroll.com
- **Password**: super123
- **Access**: Can approve payrolls, view subordinates

### Supervisor 2
- **Email**: supervisor2@payroll.com
- **Password**: super123
- **Access**: Can approve payrolls, view subordinates

### Employees
- **Email**: employee1@payroll.com to employee5@payroll.com
- **Password**: emp123
- **Access**: View own payroll, profile

## 📋 Quick Test Flow

1. **Login as Admin**: http://localhost:3000/login
   - Email: admin@payroll.com
   - Password: admin123

2. **Create Payroll Run**:
   - Go to "Payroll Runs"
   - Click "Create Payroll Run"
   - Enter month (1-12) and year (2025)
   - Click "Create"
   - System calculates payroll for all employees

3. **View Payroll**:
   - Click on a payroll run
   - See all entries with breakdown

4. **Approve (as Supervisor)**:
   - Logout
   - Login as supervisor1@payroll.com / super123
   - Go to Payroll Runs
   - Click "Approve" on a DRAFT run

5. **Lock Payroll**:
   - Click "Lock" on an APPROVED run
   - Payroll becomes immutable

6. **Employee View**:
   - Logout
   - Login as employee1@payroll.com / emp123
   - View own payroll history

## 🛠️ API Testing

### Login Example (using curl):
```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@payroll.com", "password": "admin123"}'
```

### Create Payroll Run (after login):
```bash
curl -X POST http://localhost:8000/api/v1/payroll/payroll-runs/create_run/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"month": 1, "year": 2025}'
```

## 📊 Demo Data Created

- ✅ 1 Admin user
- ✅ 2 Supervisor users
- ✅ 5 Employee users
- ✅ 2 Grades (A, B)
- ✅ 2 Designations (Manager, Executive)
- ✅ 2 Locations (Dhaka, Chittagong)
- ✅ Salary structures with allowances
- ✅ Tax configuration (2024-2025)
- ✅ PF configuration
- ✅ Gratuity configuration
- ✅ Leave types and balances

## 🔄 To Restart Servers

### Backend:
```bash
cd backend
..\venv\Scripts\activate
python manage.py runserver
```

### Frontend:
```bash
cd frontend
npm run dev
```

## ⚠️ Note

The system is using SQLite database for quick testing. For production, switch to PostgreSQL by:
1. Creating PostgreSQL database: `payroll_db`
2. Setting `USE_SQLITE=False` in `.env` file
3. Running migrations again

---

**System Status**: ✅ **RUNNING**
**Last Updated**: $(Get-Date)
