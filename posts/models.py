from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User 



class Post(models.Model):
    title = models.CharField(max_length=50, default="Untitled Post")
    recipe = models.TextField(max_length=3550, null=True, blank=True)
    detail = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    description = models.TextField()
    image = models.ImageField(upload_to='posts/', null=True, blank=True)

    def __str__(self):
        return self.title

