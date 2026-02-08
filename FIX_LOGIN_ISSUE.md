# Fix "Failed to fetch" Login Issue

## ✅ Changes Made

1. **Added CORS support** - `django-cors-headers` installed
2. **Updated ALLOWED_HOSTS** - Added localhost and 127.0.0.1
3. **CORS configuration** - Allows requests from http://localhost:3000

## 🔄 RESTART BACKEND SERVER

**IMPORTANT**: You must restart the backend server for CORS changes to take effect!

### Steps:

1. **Stop current backend server** (if running):
   - Find the terminal where `python manage.py runserver` is running
   - Press `Ctrl+C` to stop it

2. **Restart backend**:
   ```bash
   cd backend
   ..\venv\Scripts\activate
   python manage.py runserver
   ```

3. **Verify backend is running**:
   - Should see: "Starting development server at http://127.0.0.1:8000/"
   - Test: http://localhost:8000/api/v1/auth/login/ (should return JSON)

## ✅ Verify Frontend

1. **Check frontend is running**:
   ```bash
   cd frontend
   npm run dev
   ```
   - Should be at: http://localhost:3000

2. **Test login**:
   - Go to: http://localhost:3000/login
   - Email: `admin@payroll.com`
   - Password: `admin123`
   - Should work now!

## 🔍 If Still Not Working

### Check Browser Console:
1. Open browser DevTools (F12)
2. Go to Console tab
3. Look for CORS errors or network errors

### Test API Directly:
```bash
# Using PowerShell
Invoke-WebRequest -Uri "http://localhost:8000/api/v1/auth/login/" -Method POST -ContentType "application/json" -Body '{"email":"admin@payroll.com","password":"admin123"}'
```

### Verify Backend Response:
- Open: http://localhost:8000/api/v1/auth/login/
- Should see JSON response (even if error, means server is running)

## 📋 Current Configuration

- **Backend**: http://localhost:8000
- **Frontend**: http://localhost:3000
- **CORS**: Enabled for localhost:3000
- **ALLOWED_HOSTS**: localhost, 127.0.0.1

## ⚠️ Common Issues

1. **Backend not restarted** - CORS changes require server restart
2. **Port conflict** - Check if port 8000 is available
3. **Firewall blocking** - Windows Firewall might block localhost connections
4. **Browser cache** - Clear browser cache and try again
