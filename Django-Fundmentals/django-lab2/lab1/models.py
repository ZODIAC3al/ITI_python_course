from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=200)
    pages = models.IntegerField()
    desc = models.TextField(default='')
    rate = models.FloatField(default=0.0)
    views = models.IntegerField(default=0)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.title
  