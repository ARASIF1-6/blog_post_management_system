from rest_framework import generics, permissions
from rest_framework.decorators import api_view, permission_classes
from .models import Post
from .serializers import RegisterSerializer, PostSerializer
from django.http import HttpResponse, Http404
from rest_framework_simplejwt.views import TokenObtainPairView

# Register
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

# Blog CRUD
class PostListCreateView(generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]   # Public GET
        return [permissions.IsAuthenticated()]  # POST protected

    def get_queryset(self):
        return Post.objects.all()

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]  # Public GET
        return [permissions.IsAuthenticated()]  # PUT/DELETE protected

    def get_queryset(self):
        return Post.objects.all()

    def perform_update(self, serializer):
        if self.get_object().author != self.request.user:
            raise PermissionError("Unauthorized")
        serializer.save()

    def perform_destroy(self, instance):
        if instance.author != self.request.user:
            raise PermissionError("Unauthorized")
        instance.delete()

# Protected Image View
@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def get_image(request, pk):
    try:
        post = Post.objects.get(pk=pk)
    except Post.DoesNotExist:
        raise Http404("Post not found")

    if not post.image:
        raise Http404("Image not found")

    return HttpResponse(post.image, content_type="image/jpeg")