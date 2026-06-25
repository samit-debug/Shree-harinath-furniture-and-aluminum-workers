#!/usr/bin/env python
"""Notes: Ye Django project ka command-line entry file hai."""

# manage.py ka kaam:
# - Django ke administrative commands chalana.
# - Example commands:
#   python manage.py runserver
#   python manage.py migrate
#   python manage.py createsuperuser
#   python manage.py startapp app_name
#
# Ye file root folder me hoti hai, aur config/settings.py ko use karke Django ko start karti hai.

# os module environment variables set/read karne ke kaam aata hai.
import os

# sys module command-line arguments read karne ke kaam aata hai.
# Example: python manage.py runserver me sys.argv ke andar command parts hote hain.
import sys


def main():
    """Django administrative tasks run karta hai."""

    # DJANGO_SETTINGS_MODULE Django ko batata hai ki settings file kahan hai.
    # 'config.settings' ka matlab config/settings.py.
    # setdefault ka matlab: agar value pehle se set nahi hai, tabhi ye set karega.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

    try:
        # execute_from_command_line Django ka command runner hai.
        # Ye sys.argv ko padhkar decide karta hai ki kaunsa command chalana hai.
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Agar Django install nahi hai ya virtual environment active nahi hai,
        # to ye readable error message dikhata hai.
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    # Actual Django command yahan execute hota hai.
    # Example: sys.argv = ['manage.py', 'runserver'] ho to server start hoga.
    execute_from_command_line(sys.argv)


# Ye condition ensure karti hai ki main() tabhi chale jab file direct run ho.
# Example: python manage.py runserver
# Agar koi aur file manage.py ko import kare, to main() automatic nahi chalega.
if __name__ == '__main__':
    main()
