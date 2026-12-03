from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from games import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('temporary-create-admin/', views.create_admin, name='create_admin'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)