from django.db import models


class Kitchen(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="kitchens/", blank=True)
    description = models.TextField()

    def __str__(self):
        return self.name
