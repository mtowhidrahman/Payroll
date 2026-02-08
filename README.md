# Payroll System

Production-grade Payroll, Tax, Provident Fund, and Gratuity system for Bangladesh.

## Tech Stack

- **Backend**: Django + Django REST Framework + PostgreSQL
- **Frontend**: Next.js + TypeScript

## Setup

### Backend Setup

1. Navigate to backend directory:
   ```bash
   cd backend
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create `.env` file (copy from `.env.example` and update values):
   ```bash
   DB_NAME=payroll_db
   DB_USER=postgres
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Run development server:
   ```bash
   python manage.py runserver
   ```

### Frontend Setup

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run development server:
   ```bash
   npm run dev
   ```

## Project Structure

```
Payroll/
├── backend/
│   ├── apps/           # Django apps
│   ├── payroll_backend/ # Django project settings
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── app/            # Next.js app directory
│   ├── components/      # React components
│   ├── lib/            # Utilities & API clients
│   ├── types/          # TypeScript types
│   └── hooks/          # Custom React hooks
└── Master Config.md    # System requirements
```
