from django.db import models


class Redesocials(models.Model):
    name = models.CharField(max_length=100)
    link = models.URLField()

    class Meta:
        verbose_name = 'Red Social'
        verbose_name_plural = 'Redes Sociales'

    def __str__(self):
        return self.name
