# PythonAnywhere Deployment - Production Setup

## Step 0: Generate Secret Key (Do This First - Keep It Safe!)
Run this command locally to generate a secure secret key:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
Copy the output and **save it safely** - you'll need it for Step 2.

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

## Step 2: Update Django Settings (BEFORE anything else)
Edit `config/settings.py`:
```python
DEBUG = False
SECRET_KEY = 'paste-your-generated-key-here'
ALLOWED_HOSTS = ['allan01941.pythonanywhere.com']
```
Then commit and push:
```bash
git add config/settings.py
git commit -m "production settings"
git push
```

## Step 3: Setup Environment & Install
```bash
mkvirtualenv --python=/usr/bin/python3.10 myenv
source myenv/bin/activate
pip install -r requirements.txt
```

## Step 4: Run Django Setup
```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

## Step 5: Create Web App in PythonAnywhere
1. Go to **Web** tab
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
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

## Step 6: Configure Static Files
In **Web** tab → Static files:
- URL: `/static/`
- Directory: `/home/allan01941/JuteBD/staticfiles`

## Step 7: Reload & Go Live
Click **Reload** button. Your site is live at `allan01941.pythonanywhere.com`

---

## Security Checklist
✓ DEBUG = False in settings.py  
✓ SECRET_KEY is secret (not in version control)  
✓ ALLOWED_HOSTS set to your domain  
✓ Static files configured  
✓ Database migrations run  

**Never commit your secret key to Git!**
