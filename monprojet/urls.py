from django.contrib import admin
from django.urls import path
from blog.views import home   # on importe la vue home depuis blog

urlpatterns = [
    path('admin/', admin.site.urls),   # page admin
    path('', home),                    # page d'accueil du site
]