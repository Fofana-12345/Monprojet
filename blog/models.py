#from django.db import models

# Create your models here.
from django.db import models

# Modèle représentant un article de blog
class Article(models.Model): 

    # titre de l'article
    titre = models.CharField(max_length=200)

    # contenu complet de l'article
    contenu = models.TextField()

    # date de publication automatique
    date_publication = models.DateTimeField(auto_now_add=True)

    # ce qui sera affiché dans l'administration
    def __str__(self):
        return self.titre