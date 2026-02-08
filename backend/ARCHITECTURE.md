# Payroll System Architecture

## Project Structure

```
backend/
├── apps/
│   ├── users/              # User authentication & management
│   │   ├── models.py       # Custom User model (email-based, role-based)
│   │   ├── serializers.py  # JWT token serializers with custom claims
│   │   ├── views.py        # Login API endpoint
│   │   ├── urls.py         # Auth routes: /api/v1/auth/
│   │   └── admin.py        # Django admin configuration
│   │
│   └── master_data/        # Master data management
│       ├── models.py       # Grade, Designation, Location, EmploymentType
│       ├── serializers.py  # DRF serializers for all models
│       ├── views.py        # ViewSets for CRUD operations
│       ├── permissions.py  # IsAdminOrReadOnly permission class
│       ├── urls.py         # Master data routes: /api/v1/master-data/
│       └── admin.py        # Django admin configuration
│
├── payroll_backend/        # Django project settings
│   ├── settings.py         # Main configuration (JWT, DRF, DB)
│   └── urls.py             # Root URL configuration
│
└── manage.py
```

## Architecture Principles

### 1. Clean Architecture
- **Separation of Concerns**: Each app has a single responsibility
- **Layered Structure**: Models → Serializers → Views → URLs
- **Reusable Components**: Permissions, serializers are modular

### 2. Apps Structure
- **apps/users**: Authentication and user management
- **apps/master_data**: Reference data (configurable master data)
- Future apps will follow the same pattern:
  - `apps/employees`: Employee management
  - `apps/payroll`: Payroll calculation logic
  - `apps/attendance`: Attendance tracking
  - `apps/tax`: Tax calculation
  - `apps/pf`: Provident Fund management
  - `apps/gratuity`: Gratuity calculation

### 3. API Design
- **Versioning**: All APIs under `/api/v1/`
- **RESTful**: Standard HTTP methods (GET, POST, PUT, PATCH, DELETE)
- **Consistent**: All endpoints follow same patterns

## Role-Based Authentication Flow

### 1. Login Process

```
User Request → POST /api/v1/auth/login/
  ↓
Email + Password
  ↓
CustomTokenObtainPairSerializer validates credentials
  ↓
JWT Token Generated with custom claims:
  - user_id
  - role (ADMIN/SUPERVISOR/EMPLOYEE)
  ↓
Response: { access, refresh, user }
```

### 2. Token Structure

JWT tokens contain:
- **Standard claims**: exp, iat, jti
- **Custom claims**: 
  - `user_id`: User's database ID
  - `role`: User's role (ADMIN/SUPERVISOR/EMPLOYEE)

### 3. API Access Flow

```
Client Request → Includes: Authorization: Bearer <token>
  ↓
JWTAuthentication middleware validates token
  ↓
Extracts user_id and role from token
  ↓
Loads User object from database
  ↓
Permission Check (IsAdminOrReadOnly):
  - ADMIN: Full CRUD access
  - SUPERVISOR/EMPLOYEE: Read-only access
  ↓
ViewSet processes request
```

### 4. Permission System

**IsAdminOrReadOnly Permission Class:**
- **Safe Methods** (GET, HEAD, OPTIONS): All authenticated users can access
- **Write Methods** (POST, PUT, PATCH, DELETE): Only ADMIN role allowed

This is enforced at the ViewSet level using `permission_classes = [IsAdminOrReadOnly]`

## Master Data APIs

### Endpoints

All under `/api/v1/master-data/`:

1. **Grades**: `/api/v1/master-data/grades/`
2. **Designations**: `/api/v1/master-data/designations/`
3. **Locations**: `/api/v1/master-data/locations/`
4. **Employment Types**: `/api/v1/master-data/employment-types/`

### Features

- **Filtering**: `?is_active=true`, `?grade=1`
- **Search**: `?search=manager`
- **Ordering**: `?ordering=name`, `?ordering=-created_at`
- **Pagination**: 20 items per page

### Access Control

- **ADMIN**: Can create, read, update, delete
- **SUPERVISOR/EMPLOYEE**: Can only read (list, retrieve)

## How Payroll Logic Will Plug In

### 1. Future App Structure

```
apps/
├── payroll/
│   ├── models.py
│   │   ├── SalaryStructure    # Configurable salary components
│   │   ├── PayrollConfig      # Tax slabs, PF rules, etc.
│   │   ├── PayrollRun         # Monthly payroll execution
│   │   └── PayrollEntry       # Individual employee payroll
│   │
│   ├── services/
│   │   ├── payroll_calculator.py  # Core calculation logic
│   │   ├── tax_calculator.py      # Tax calculation service
│   │   ├── pf_calculator.py       # PF calculation service
│   │   └── gratuity_calculator.py # Gratuity calculation service
│   │
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
```

### 2. Integration Points

**Master Data Integration:**
- Employee model will reference: Grade, Designation, Location, EmploymentType
- These determine salary structure and calculation rules

**Configuration-Driven:**
- All rules stored in database (SalaryStructure, PayrollConfig)
- No hardcoded percentages or limits
- Services read from database to calculate

**Service Layer Pattern:**
```
View → Serializer → Service → Model
```

Example:
```python
# views.py
def calculate_payroll(request, employee_id):
    employee = Employee.objects.get(id=employee_id)
    payroll = PayrollCalculator.calculate(employee)
    return Response(PayrollSerializer(payroll).data)

# services/payroll_calculator.py
class PayrollCalculator:
    @staticmethod
    def calculate(employee):
        # Read rules from database
        salary_structure = SalaryStructure.objects.get(grade=employee.grade)
        tax_config = TaxConfig.objects.filter(active=True).first()
        
        # Calculate using services
        base_salary = salary_structure.base_salary
        tax = TaxCalculator.calculate(base_salary, tax_config)
        pf = PFCalculator.calculate(base_salary, employee)
        
        # Return calculated payroll
        return PayrollEntry(...)
```

### 3. Approval Flow Integration

**Current Setup:**
- SUPERVISOR role exists
- Can be extended for approval workflows

**Future Extension:**
```python
# models.py
class PayrollRun(models.Model):
    status = models.CharField(choices=[
        ('DRAFT', 'Draft'),
        ('PENDING_APPROVAL', 'Pending Approval'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ])
    approved_by = models.ForeignKey(User, ...)
    approved_at = models.DateTimeField(...)
```

**Permission Extension:**
```python
# permissions.py
class CanApprovePayroll(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['ADMIN', 'SUPERVISOR']
```

## Database Configuration

### PostgreSQL Setup

1. Create database:
```sql
CREATE DATABASE payroll_db;
```

2. Environment variables (`.env`):
```
DB_NAME=payroll_db
DB_USER=postgres
DB_PASSWORD=hrrittik7890
DB_HOST=localhost
DB_PORT=5432
```

3. Run migrations:
```bash
python manage.py migrate
```

## API Endpoints Summary

### Authentication
- `POST /api/v1/auth/login/` - Login (all roles)
- `POST /api/v1/auth/token/refresh/` - Refresh JWT token
- `GET /api/v1/auth/me/` - Get current user

### Master Data (ADMIN: CRUD, Others: Read-only)
- `GET /api/v1/master-data/grades/` - List grades
- `POST /api/v1/master-data/grades/` - Create grade (ADMIN only)
- `GET /api/v1/master-data/grades/{id}/` - Get grade
- `PUT /api/v1/master-data/grades/{id}/` - Update grade (ADMIN only)
- `DELETE /api/v1/master-data/grades/{id}/` - Delete grade (ADMIN only)

Same pattern for: designations, locations, employment-types

## Next Steps

1. **Employee Management**: Create Employee model referencing master data
2. **Salary Configuration**: Create configurable salary structure models
3. **Payroll Services**: Implement calculation logic in service layer
4. **Tax/PF/Gratuity**: Create separate services for each calculation
5. **Approval Workflow**: Extend SUPERVISOR role for approvals
6. **Attendance Integration**: Link attendance to payroll calculation
