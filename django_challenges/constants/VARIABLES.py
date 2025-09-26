from pathlib import Path


# GETTING THE PROJECT HOME DIRECTORY PATH
BASE_DIR = Path(__file__).resolve().parent.parent.parent


# SETTINGS GENERALS INFORMATIONS
SECRET_KEY = 'django-insecure-g&5k=u3)w=b9-t61pz#&j@j_amn4f2)lm^&fhn)jfe^r+u6mqy'
DEBUG = False
ALLOWED_HOSTS = [
    "localhost",
    "django-challenges.onrender.com",
    "djangochallenges.netlify.app",
    "*",
]

# TEMPLATES_DIRS = None

STATIC_ROOT = BASE_DIR / "staticfiles"
STATIC_URL = 'static/'

STATICFILES_DIRS = [
    BASE_DIR / 'static'
]

# MEDIA_URL = None
# MEDIA_ROOT = None



# SETTINGS DATABASES INFORMATIONS
DB_ENGINE = "django.db.backends.sqlite3"
DB_NAME = BASE_DIR / 'django_challenges' / 'constants' / 'db.sqlite3'
DB_USER = None
DB_PASSWORD = None
DB_HOST = None
DB_PORT = None
