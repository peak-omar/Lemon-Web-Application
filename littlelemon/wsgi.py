"""
WSGI config for littlelemon project.

It exposes the WSGI callable as a module-level variable named ``application``.

This file is used by WSGI-compatible web servers (e.g., Gunicorn, uWSGI) 
to serve your Django application.

For more information, see:
https://docs.djangoproject.com/en/5.0/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Default to production settings if not specified
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "littlelemon.settings")

application = get_wsgi_application()
