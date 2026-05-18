# Sample WSGI file for PythonAnywhere
# Copy the content from this file to your PythonAnywhere WSGI configuration
# Replace yourusername with your actual PythonAnywhere username

import os
import sys

# Add your project to the Python path
path = '/home/yourusername/JuteBD'
if path not in sys.path:
    sys.path.append(path)

# Set Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

# Optional: Load environment variables from .env
try:
    from dotenv import load_dotenv
    load_dotenv('/home/yourusername/JuteBD/.env')
except ImportError:
    pass
except Exception as e:
    print(f"Warning: Could not load .env file: {e}")

# Get WSGI application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
