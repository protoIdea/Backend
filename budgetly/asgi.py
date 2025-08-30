"""
ASGI config for budgetly project.
"""

import os

from django.core.asgi import get_asgi_application

import utils.transport
import utils.session
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'budgetly.settings')

application = get_asgi_application()

