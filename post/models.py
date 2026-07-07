from django.db import models
from django.utils.text import slugify
import uuid
from django.conf import settings
from category.models import Category
# Create your models here.

class Post(models.Model):
    post_image = models.ImageField(upload_to='posts/', blank=True)
    title = models.TextField()
    content = models.TextField()
    slug = models.SlugField(unique=True, blank=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="posts"
    )

    comments_count = models.PositiveIntegerField(default=0)
    views = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.title}-{uuid.uuid4().hex[:4]}")

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

