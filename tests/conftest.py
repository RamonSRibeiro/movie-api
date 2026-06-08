"""
Pytest configuration for the tests.
"""
import django
import os
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movies_api.settings')
django.setup()
