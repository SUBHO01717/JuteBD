# PythonAnywhere Deployment - Simple Guide

## Before You Start
- Have your GitHub username/password or use SSH key
- Your domain: `allan01941.pythonanywhere.com`

---

## Step 1: Create Account & Upload Project
1. Sign up at https://www.pythonanywhere.com
2. Open **Bash console**
3. Clone your project:
```bash
cd ~
git clone https://github.com/your-username/JuteBD.git
cd JuteBD
```

## Step 2: Setup & Install Dependencies
```bash
mkvirtualenv --python=/usr/bin/python3.10 myenv
source myenv/bin/activate
pip install -r requirements.txt
```

## Step 3: Prepare Django
```bash
# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
```

## Step 4: Create Web App
1. Go to **Web** tab in PythonAnywhere
2. Click **Add a new web app**
3. Select **Manual configuration** → **Python 3.10**
4. Edit the WSGI file (replace everything):
```python
import os
import sys
path = '/home/allan01941/JuteBD'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'
os.environ['SECRET_KEY'] = 'your-secret-key-from-settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
**Note:** Replace `'your-secret-key-from-settings'` with the actual SECRET_KEY from your `config/settings.py`

## Step 5: Configure Static Files
In **Web** tab, find "Static files" section:
- URL: `/static/`
- Directory: `/home/allan01941/JuteBD/staticfiles`

## Step 6: Update Django Settings
In `config/settings.py`, change:
```python
DEBUG = False
ALLOWED_HOSTS = ['allan01941.pythonanywhere.com']
```

## Step 7: Reload
Click **Reload** button in Web tab. Your site is live at `allan01941.pythonanywhere.com`

---

## Troubleshooting
- **Static files not showing?** Run `python manage.py collectstatic --noinput` again
- **404 errors?** Check `ALLOWED_HOSTS` includes your domain
- **Database errors?** Ensure `db.sqlite3` exists and migrations ran
