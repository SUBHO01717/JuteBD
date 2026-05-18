# JuteBD PythonAnywhere Deployment Guide

## Quick Summary

Your JuteBD Django application is ready for PythonAnywhere free tier deployment! Here's what has been prepared:

### Files Created for Deployment:
1. **PYTHONANYWHERE_SETUP.md** - Step-by-step setup guide
2. **DEPLOYMENT_CHECKLIST.md** - Detailed pre and post-deployment checklist
3. **pythonanywhere_wsgi_sample.py** - Sample WSGI configuration
4. **config/settings_production.py** - Production-ready settings
5. **.env.example** - Environment variables template
6. **deploy.sh** - Local deployment preparation script

### Your Current Setup:
- ✅ Django application configured
- ✅ Static files configured
- ✅ Media files configured
- ✅ Database migrations ready
- ✅ Admin site configured
- ✅ Environment variable support added
- ✅ Requirements.txt updated with python-dotenv

## Quick Start (5 Steps)

### 1. Create PythonAnywhere Account (FREE)
```
Visit: https://www.pythonanywhere.com
Sign up → Confirm email → Login
```

### 2. Prepare Your Code
```bash
# In your terminal (local machine)
cd ~/JuteBD
source env/bin/activate  # Activate your virtual environment
bash deploy.sh           # Run preparation script
```

### 3. Upload to PythonAnywhere
```bash
# In PythonAnywhere Bash console
cd ~
git clone https://github.com/YOUR_USERNAME/JuteBD.git
cd JuteBD
mkvirtualvenv --python=/usr/bin/python3.10 myvenv
source myvenv/bin/activate
pip install -r requirements.txt
```

### 4. Configure Web App
- Go to **Web** tab
- Click **Add new web app**
- Choose **Manual configuration** → **Python 3.10**
- Edit WSGI file (use `pythonanywhere_wsgi_sample.py` as reference)
- Add static files mapping: `/static/` → `/home/yourusername/JuteBD/staticfiles`

### 5. Set Up Database & Launch
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

Then reload your web app and visit: `https://yourusername.pythonanywhere.com`

## Important Configuration

### Before Deployment:
1. **Generate SECRET_KEY**:
   ```bash
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

2. **Create .env file** (in project root):
   ```
   DEBUG=False
   SECRET_KEY=your-generated-key-here
   ALLOWED_HOSTS=yourusername.pythonanywhere.com
   BASE_URL=https://yourusername.pythonanywhere.com
   ```

3. **Update ALLOWED_HOSTS** in `config/settings.py` or use .env

### Settings Already Updated:
- ✅ `STATIC_ROOT` configured
- ✅ `MEDIA_ROOT` configured
- ✅ Environment variable support added
- ✅ Security settings prepared
- ✅ Python-dotenv support added

## Key Differences: Local vs PythonAnywhere

| Aspect | Local | PythonAnywhere |
|--------|-------|---|
| Domain | localhost:8000 | yourusername.pythonanywhere.com |
| DEBUG | True | False |
| ALLOWED_HOSTS | localhost | yourusername.pythonanywhere.com |
| Static Files | Direct path | Collected in staticfiles/ |
| Database | db.sqlite3 | db.sqlite3 (same) |
| Email | Console | Console or SMTP |

## Free Tier Limitations
- 512MB RAM
- No custom domain
- Daily limits on web access
- Single app configuration
- **Upgraded tier includes**: Custom domains, more storage, better performance

## Troubleshooting Links
- [PythonAnywhere Help](https://help.pythonanywhere.com)
- [Django Documentation](https://docs.djangoproject.com)
- [Common Issues](DEPLOYMENT_CHECKLIST.md#troubleshooting)

## After Going Live

### Monitor Your App
1. Check error logs in PythonAnywhere Web tab
2. Monitor resource usage
3. Test key features regularly

### Maintenance
- Update dependencies: `pip install -r requirements.txt --upgrade`
- Backup database regularly
- Monitor email logs

### Growth Path
- Start on free tier
- Monitor performance
- Upgrade when needed (paid plans offer more resources)

## Support & Next Steps

For detailed step-by-step instructions:
1. Read **PYTHONANYWHERE_SETUP.md** first
2. Follow **DEPLOYMENT_CHECKLIST.md**
3. Use **pythonanywhere_wsgi_sample.py** for configuration
4. Refer to `.env.example` for environment variables

---

**Ready to deploy?** Start with the PythonAnywhere account creation, then follow the setup guide! 🚀
