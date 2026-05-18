# PythonAnywhere Deployment Checklist

## Pre-Deployment Checklist

### 1. Local Testing
- [ ] Test locally: `python manage.py runserver`
- [ ] All features working correctly
- [ ] No console errors or warnings
- [ ] Database migrations up to date: `python manage.py migrate`

### 2. Code Preparation
- [ ] Update `ALLOWED_HOSTS` in settings.py with your PythonAnywhere domain
  - Format: `yourusername.pythonanywhere.com`
- [ ] Generate a strong SECRET_KEY
- [ ] Add to .env file or settings
- [ ] Remove any hardcoded passwords/tokens
- [ ] Check for DEBUG statements in code

### 3. Dependencies
- [ ] Update requirements.txt: `pip freeze > requirements.txt`
- [ ] Include python-dotenv: `pip install python-dotenv`
- [ ] Add .gitignore with `.env`, `*.pyc`, `__pycache__`, `db.sqlite3`

### 4. Version Control (if using Git)
- [ ] Commit all changes: `git add . && git commit -m "Ready for deployment"`
- [ ] Push to remote: `git push origin main`

## PythonAnywhere Setup Steps

### Step 1: Create Account
1. Visit https://www.pythonanywhere.com
2. Sign up for FREE tier
3. Confirm email
4. Log in to dashboard

### Step 2: Upload Code
**Option A: Using Git (Recommended)**
1. Click "Bash" console
2. Run:
```bash
cd ~
git clone https://github.com/your-username/JuteBD.git
cd JuteBD
```

**Option B: Manual Upload**
1. Use Web interface to upload files OR
2. Upload as ZIP and extract in bash console

### Step 3: Set Up Python Environment
In Bash console:
```bash
cd ~/JuteBD
mkvirtualvenv --python=/usr/bin/python3.10 myvenv
source myvenv/bin/activate
pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
python manage.py createsuperuser
```

### Step 4: Configure Web App
1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select Python 3.10
5. Click Next

### Step 5: Configure WSGI File
1. Edit WSGI configuration file at: `/var/www/yourusername_pythonanywhere_com_wsgi.py`
2. Replace content with:
```python
import os
import sys

path = '/home/yourusername/JuteBD'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### Step 6: Configure Static Files
In Web tab, under "Static files":
1. Click "Add a new static files mapping"
2. URL: `/static/`
3. Directory: `/home/yourusername/JuteBD/staticfiles`
4. Click Add

### Step 7: Configure Virtual Environment
In Web tab:
1. Find "Virtualenv" section
2. Enter: `/home/yourusername/JuteBD/myvenv`

### Step 8: Environment Variables (Optional but Recommended)
In Bash console, create .env file:
```bash
cd ~/JuteBD
nano .env
```
Add:
```
DEBUG=False
SECRET_KEY=your-generated-secret-key
ALLOWED_HOSTS=yourusername.pythonanywhere.com
BASE_URL=https://yourusername.pythonanywhere.com
```

### Step 9: Reload Web App
1. Go to Web tab
2. Click "Reload yourusername.pythonanywhere.com"
3. Wait 30 seconds for reload to complete

### Step 10: Test
1. Visit: https://yourusername.pythonanywhere.com
2. Check admin panel: https://yourusername.pythonanywhere.com/admin
3. Login with superuser credentials

## Troubleshooting

### 404 Errors
- [ ] Check ALLOWED_HOSTS includes your domain
- [ ] Verify static files path
- [ ] Check error log in Web tab

### Static Files Not Loading
```bash
cd ~/JuteBD
python manage.py collectstatic --noinput
```
Then reload web app.

### Database Errors
```bash
cd ~/JuteBD
python manage.py migrate
```

### Permission Denied
```bash
chmod -R 755 ~/JuteBD
```

### Import Errors
- [ ] Check virtual environment is activated
- [ ] Run: `pip install -r requirements.txt` again
- [ ] Check WSGI file path is correct

## Free Tier Limitations
- 512MB RAM
- Limited daily web access
- No custom domains (yourusername.pythonanywhere.com only)
- Can be reloaded daily
- No HTTPS on custom domains (on free tier)

## Post-Deployment
- [ ] Test all features
- [ ] Create admin user
- [ ] Add content to database
- [ ] Monitor error logs in Web tab
- [ ] Set up backup process

## Upgrading from Free Tier
When ready to upgrade:
1. Add custom domain support
2. Get dedicated IP
3. Enable always-on web apps
4. Get more storage and CPU

## Support
- PythonAnywhere Help: https://help.pythonanywhere.com
- Django Documentation: https://docs.djangoproject.com
