"""
Notes: Ye ASGI configuration file hai.

ASGI ka full form: Asynchronous Server Gateway Interface.

Is file ka kaam:
- ASGI server ko Django application start karne ka entry point dena.
- Async features ke liye useful hota hai, jaise WebSocket, long-running connections,
  background-style async handling, etc.
- Deployment me agar ASGI server use ho, to server yahan ke application variable ko load karta hai.

ASGI docs: https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

# os module environment variables set/read karne ke kaam aata hai.
import os

# get_asgi_application Django ka ASGI application object banata hai.
from django.core.asgi import get_asgi_application


# DJANGO_SETTINGS_MODULE environment variable Django ko batata hai settings file ka path.
# 'config.settings' ka matlab config/settings.py.
# setdefault ka matlab: agar ye variable pehle se set nahi hai tabhi is value ko set karo.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# application ASGI callable hai.
# ASGI server isi variable ko import karke Django project ko run karta hai.
application = get_asgi_application()
