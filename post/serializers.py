from rest_framework import serializers
from .models import Post


class PostSerializer(serializers.ModelSerializer):
    comments_count = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = ['title','content','created_at','id','post_image','slug','updated_at','comments_count','category']
        read_only_fields = ['id','slug','created_at','updated_at']

    def get_comments_count(self, obj):
        return obj.comments.count()

