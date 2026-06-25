"""
Notes: Ye WSGI configuration file hai.

WSGI ka full form: Web Server Gateway Interface.

Is file ka kaam:
- WSGI server ko Django application start karne ka entry point dena.
- Traditional Python web deployment me WSGI ka use bahut common hai.
- Deployment me agar WSGI server use ho, to server yahan ke application variable ko load karta hai.

WSGI docs: https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

# os module environment variables set/read karne ke kaam aata hai.
import os

# get_wsgi_application Django ka WSGI application object banata hai.
from django.core.wsgi import get_wsgi_application


# DJANGO_SETTINGS_MODULE environment variable Django ko batata hai settings file ka path.
# 'config.settings' ka matlab config/settings.py.
# setdefault ka matlab: agar ye variable pehle se set nahi hai tabhi is value ko set karo.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# application WSGI callable hai.
# WSGI server isi variable ko import karke Django project ko run karta hai.
application = get_wsgi_application()
