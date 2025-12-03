import os
import environ
from distutils.util import strtobool
from configurations import Configuration
from corsheaders.defaults import default_headers

BASE_DIR = environ.Path(__file__) - 3
BASE_DIR.path("apps")


class Common(Configuration):

    INSTALLED_APPS = (
        "django.contrib.admin",
        "django.contrib.auth",
        "django.contrib.contenttypes",
        "django.contrib.sessions",
        "django.contrib.messages",
        "django.contrib.staticfiles",
        'corsheaders',
        # Third party apps
        "rest_framework",  # utilities for rest apis
        "rest_framework.authtoken",  # token authentication
        "django_filters",  # for filtering rest endpoints
    )

    # https://docs.djangoproject.com/en/2.0/topics/http/middleware/
    MIDDLEWARE = (
        "django.middleware.security.SecurityMiddleware",
        "django.contrib.sessions.middleware.SessionMiddleware",
        'corsheaders.middleware.CorsMiddleware',
        "django.middleware.common.CommonMiddleware",
        "django.middleware.csrf.CsrfViewMiddleware",
        "django.contrib.auth.middleware.AuthenticationMiddleware",
        "django.contrib.messages.middleware.MessageMiddleware",
        "django.middleware.clickjacking.XFrameOptionsMiddleware"
    )

    CORS_ALLOW_ALL_ORIGINS = True
    CORS_ALLOW_HEADERS = list(default_headers) + [
    'x-id-acceso'
]
    CORS_ALLOW_METHODS = [
    'DELETE',
    'GET',
    'OPTIONS',  # ⚠️ este es clave
    'PATCH',
    'POST',
    'PUT',
]
    ALLOWED_HOSTS = ["*"]
    ALLOWED_HOSTS.extend(
        filter(
            None,
            os.environ.get("ALLOWED_HOSTS", "*").split(","),
        )
    )
    ROOT_URLCONF = "cards.urls"
    SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "DJANGO_SECRET_KEY")
    WSGI_APPLICATION = "cards.wsgi.application"


    # General
    APPEND_SLASH = False
    TIME_ZONE = "UTC"
    LANGUAGE_CODE = "en-us"
    # If you set this to False, Django will make some optimizations so as not
    # to load the internationalization machinery.
    USE_I18N = False
    USE_L10N = True
    USE_TZ = True
    LOGIN_REDIRECT_URL = "/"

    # Static files (CSS, JavaScript, Images)
    # https://docs.djangoproject.com/en/2.0/howto/static-files/

    STATIC_URL = "/static/static/"
    MEDIA_URL = "/static/media/"

    MEDIA_ROOT = "/vol/web/media"
    STATIC_ROOT = "/vol/web/static"

    TEMPLATES = [
        {
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "DIRS": [
                "cards/templates",
            ],
            "APP_DIRS": True,
            "OPTIONS": {
                "context_processors": [
                    "django.template.context_processors.debug",
                    "django.template.context_processors.request",
                    "django.contrib.auth.context_processors.auth",
                    "django.contrib.messages.context_processors.messages",
                ],
            },
        },
    ]

    # Set DEBUG to False as a default for safety
    # https://docs.djangoproject.com/en/dev/ref/settings/#debug
    DEBUG = strtobool(os.getenv("DJANGO_DEBUG", "True"))

    # Password Validation
    # https://docs.djangoproject.com/en/2.0/topics/auth/passwords/#module-django.contrib.auth.password_validation
    AUTH_PASSWORD_VALIDATORS = [
        {
            "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
        },
        {
            "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        },
        {
            "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
        },
        {
            "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
        },
    ]

    # Logging
    LOGGING = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "django.server": {
                "()": "django.utils.log.ServerFormatter",
                "format": "[%(server_time)s] %(message)s",
            },
            "verbose": {
                "format": "[%(levelname)s] %(asctime)s %(module)s %(process)d %(thread)d %(message)s",
            },
            "simple": {
                "format": "[%(levelname)s] %(message)s",
            },
        },
        "filters": {
            "require_debug_true": {
                "()": "django.utils.log.RequireDebugTrue",
            },
        },
        "handlers": {
            "django.server": {
                "level": "INFO",
                "class": "logging.StreamHandler",
                "formatter": "django.server",
            },
            "console": {
                "level": "DEBUG",
                "class": "logging.StreamHandler",
                "formatter": "simple",
            },
            "mail_admins": {
                "level": "ERROR",
                "class": "django.utils.log.AdminEmailHandler",
            },
        },
        "loggers": {
            "django": {
                "handlers": ["console"],
                "level": "INFO",
                "propagate": True,
            },
            "django.server": {
                "handlers": ["django.server"],
                "level": "INFO",
                "propagate": False,
            },
            "django.request": {
                "handlers": ["mail_admins", "console"],
                "level": "ERROR",
                "propagate": False,
            },
            "django.db.backends": {
                "handlers": ["console"],
                "level": "INFO",
                "propagate": False,
            },
            "utils": {
                "handlers": ["console"],
                "level": "INFO",
                "propagate": False,
            },
        },
    }

    # Django Rest Framework
    REST_FRAMEWORK = {
        "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
        "PAGE_SIZE": int(os.getenv("DJANGO_PAGINATION_LIMIT", 10)),
        "DATETIME_FORMAT": "%Y-%m-%dT%H:%M:%S%z",
        "DEFAULT_RENDERER_CLASSES": (
            "rest_framework.renderers.JSONRenderer",
            "rest_framework.renderers.BrowsableAPIRenderer",
        ),
        "DEFAULT_AUTHENTICATION_CLASSES": [],
        "DEFAULT_PERMISSION_CLASSES": [],
        "UNAUTHENTICATED_USER": None,
    }

    REDIS_HOST= os.getenv("REDIS_HOST", "172.24.0.2") 
    REDIS_PORT= os.getenv("REDIS_PORT", "6379") 
 
    CACHES = { 
    "default": { 
        "BACKEND": "django_redis.cache.RedisCache", 
        "LOCATION": f"redis://{REDIS_HOST}:{REDIS_PORT}/1",
        "OPTIONS": { 
            "CLIENT_CLASS": "django_redis.client.DefaultClient", 
        } 
    } 
}

    # Es nesesaria para el middleware
    MIDDLEWARE_API_NAME = os.getenv("MIDDLEWARE_API_NAME")

    MICROSERVICE_PREFIX = os.getenv("MICROSERVICE_PREFIX")
    MICROSERVICE_VERSION = os.getenv("MICROSERVICE_VERSION")

    SERVICE_SECURITY_URL = os.getenv("SERVICE_SECURITY_URL")
    SERVICE_SECURITY_PREFIX = os.getenv("SERVICE_SECURITY_PREFIX")
    SERVICE_SECURITY_VERSION = os.getenv("SERVICE_SECURITY_VERSION")
    SERVICE_SECURITY_KEYS_PATH = os.getenv("SERVICE_SECURITY_KEYS_PATH")

    DB_NAME = os.getenv("DB_NAME", "monederoDigitalDB")
    DB_USER = os.getenv("DB_USER", "nimda")
    DB_PASS = os.getenv("DB_PASS", "nimdanimda")
    DB_PORT = os.getenv("DB_PORT", "27018")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_TLS = os.getenv("DB_TLS", "true")
    DB_TLS_CA_FILE = os.getenv("DB_TLS_CA_FILE", "global-bundle.pem")
    DB_RETRY_WRITES = os.getenv("DB_RETRY_WRITES", "false")
    DB_REPLICA_SET = os.getenv("DB_REPLICA_SET", "rs0")
