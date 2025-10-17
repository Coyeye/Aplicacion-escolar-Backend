from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views.bootstrap import VersionView
from web_movil_escolar_api.views import bootstrap
from web_movil_escolar_api.views import users
from web_movil_escolar_api.views import auth
#from web_movil_escolar_api.views import alumnos, maestros


urlpatterns = [
    #create admin
    path('admin/', users.AdminView.as_view()),
    #Admin data
    path('lista-admins/', users.AdminAll.as_view()),
    #edit admin
    #path('admins-edit/', users.AdminsViewEdit.as_view()),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
