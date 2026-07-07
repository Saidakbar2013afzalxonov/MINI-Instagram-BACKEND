from django.shortcuts import render
from post.models import Post
from post.serializers import PostSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.generics import ListAPIView

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [AllowAny()]
        return [IsAuthenticated()]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)    

    def veiws_count(self, request, *args, **kwargs):
        post = self.get_object()

        post.views += 1
        post.save()

        serializer = self.get_serializer(post)
        return Response(serializer.data)
    
class MyPostsAPIView(ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Post.objects.filter(user=self.request.user)


