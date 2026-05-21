from django.db import models
from django.contrib.auth.models import User


class Categorias(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='blog/', null=True, blank=True)

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    categories = models.ManyToManyField(Categorias)

    class Meta:
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'

    def __str__(self):
        return self.title
