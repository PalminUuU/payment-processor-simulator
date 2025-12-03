import os
from django.core.asgi import get_asgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cards.config")
os.environ.setdefault("DJANGO_CONFIGURATION", "Local")


application = get_asgi_application()
