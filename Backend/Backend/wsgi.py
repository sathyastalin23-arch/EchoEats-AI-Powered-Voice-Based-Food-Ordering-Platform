"""
WSGI config for Backend project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os
import sys
from pathlib import Path

from django.core.wsgi import get_wsgi_application

# Add the Django project directory to sys.path so WSGI servers can start the
# application from the repository root as well as from the Backend directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# When imported with the repository-root package path
# (Backend.Backend.wsgi), expose the inner project package as Backend so the
# settings and URL modules keep the names used by Django.
if __package__ == 'Backend.Backend':
    sys.modules['Backend'] = sys.modules['Backend.Backend']

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Backend.settings')

application = get_wsgi_application()
