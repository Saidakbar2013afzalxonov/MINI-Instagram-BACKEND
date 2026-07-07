from rest_framework import serializers
from .models import Comment
from post.serializers import PostSerializer
from users.serializers import UserSerializer

class CommentSerializer(serializers.ModelSerializer):
    post = PostSerializer(
        source = 'post.title',
        read_only = True
    )
    user = UserSerializer(
        source = 'user.username',
        read_only = True
    )


    class Meta:
        model = Comment
        fields = ['id','comment_text','created_at','user','post']
        read_only_fields = ['id','created_at']