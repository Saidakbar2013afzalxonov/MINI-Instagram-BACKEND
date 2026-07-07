from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import MyPostsAPIView
from .views import PostViewSet

router = DefaultRouter()
router.register("", PostViewSet, basename="post")

urlpatterns = [
    path("", include(router.urls)),
    path("my-posts/", MyPostsAPIView.as_view()),
]