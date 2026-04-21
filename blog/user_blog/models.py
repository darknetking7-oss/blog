from django.db import models
from django.contrib.auth.models import User

class user_blog(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE) # User wise post ke liye
    title = models.CharField(max_length=255)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title