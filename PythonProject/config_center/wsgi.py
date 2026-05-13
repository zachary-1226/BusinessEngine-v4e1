"""
WSGI config for ZacharyEngine project.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'config_center.settings')

application = get_wsgi_application()
