import os

from .defaults import *


ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS').split(',')


STATIC_ROOT = os.getenv('DJANGO_STATIC_ROOT')
MEDIA_ROOT = os.getenv('DJANGO_MEDIA_ROOT')

print("STATIC_ROOT", STATIC_ROOT)
print("STATIC_URL", STATIC_URL)

print("MEDIA_ROOT", MEDIA_ROOT)
print("MEDIA_URL", MEDIA_URL)
