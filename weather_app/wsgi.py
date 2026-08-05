"""
WSGI config for weather_app project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

# import os

# from django.core.wsgi import get_wsgi_application

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'weather_app.settings')

# application = get_wsgi_application()

import os
from django.core.wsgi import get_wsgi_application  # type: ignore[import]

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'weather_app.settings')

application = get_wsgi_application()

# Tambahkan baris ini khusus untuk Vercel:
app = application