from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import BlogPost
from .serializers import BlogPostSerializer
from .permissions import IsOwner


class BlogPostViewSet(viewsets.ModelViewSet):
    serializer_class = BlogPostSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    filterset_fields = ["created_at"]
    search_fields = ["title", "content"]
    ordering_fields = ["id"]

    def get_queryset(self):
        # users only ever see their own posts
        return BlogPost.objects.filter(author=self.request.user)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
