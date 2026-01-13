from django.db import models

# Create your models here.
class Urls(models.Model):
    username = models.CharField(max_length=150, default='anonymous')
    original_url = models.URLField(max_length=2000)
    alias = models.CharField(max_length=20, unique=True)
    clicks = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username}: {self.alias} -> {self.original_url}"