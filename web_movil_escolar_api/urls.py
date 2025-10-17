from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from .views.bootstrap import VersionView
from web_movil_escolar_api.views import bootstrap, users, auth, alumnos, maestros

urlpatterns = [
    # ------------------------------
    # ADMINISTRADORES ver si no ocupo la de ant
    # ------------------------------
    path('admin/', users.AdminView.as_view(), name='admin-create'),
    path('lista-admins/', users.AdminAll.as_view(), name='admin-list'),

    # ------------------------------
    # ALUMNOS
    # ------------------------------
    path('alumno/', alumnos.AlumnoView.as_view(), name='alumno-create'),
    path('lista-alumnos/', alumnos.AlumnoAll.as_view(), name='alumno-list'),

    # ------------------------------
    # MAESTROS
    # ------------------------------
    path('maestro/', maestros.MaestroView.as_view(), name='maestro-create'),
    path('lista-maestros/', maestros.MaestroAll.as_view(), name='maestro-list'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
