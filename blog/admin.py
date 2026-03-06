from django.contrib import admin
from .models import Article

# enregistrer le modèle Article dans l'administration
admin.site.register(Article)