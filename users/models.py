from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify
import uuid

# Create your models here.
class User(AbstractUser):
    slug = models.SlugField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    picture = models.ImageField(upload_to='images/',blank=True, null=True)
    phone_number = models.TextField()
    last_seen = models.DateTimeField(
        auto_now=True
    )
    bio = models.TextField(
        blank=True
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.first_name}-{self.last_name}-{uuid.uuid4().hex[:8]}")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.first_name