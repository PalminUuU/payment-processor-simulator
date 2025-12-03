"""
URL configuration for security project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path, include
from django.conf import settings

from security.apps.status_api.resources import urls as status_urls
from security.apps.llaves_api.resources import urls as llaves_urls
from security.apps.encriptado_api.resources import urls as encriptado_urls

base_path = str(settings.MICROSERVICE_PREFIX)

urlpatterns = [
    path(base_path, include(status_urls)),
    path(base_path, include(llaves_urls)),
    path(base_path, include(encriptado_urls))
]
