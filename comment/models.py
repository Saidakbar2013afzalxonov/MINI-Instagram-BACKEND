from django.db import models
from django.conf import settings
from post.models import Post

class Comment(models.Model):
    comment_text = models.TextField()
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name = 'comments'
    )

    created_at = models.DateTimeField(auto_now_add=True)
# Create your models here.
