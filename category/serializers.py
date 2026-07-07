from rest_framework import serializers

from .models import Category


class CategorySerializer(serializers.ModelSerializer):

    posts_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = (
            "id",
            "name",
            "slug",
            "posts_count",
            "created_at",
            "updated_at"
        )

        read_only_fields = (
            "slug",
            "created_at",
            "id",
            "updated_at"
        )

    def get_posts_count(self, obj):
        return obj.posts.count()