from django.shortcuts import render
from rest_framework import generics,viewsets
from .models import Blog
from .serializers import BlogSerializers

# Create your views here.
# class BlogListCreateView(generics.ListCreateAPIView):
#     queryset = Blog.objects.all().order_by('-created_at')
#     serializer_class = BlogSerializers


# class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Blog.objects.all()
#     serializer_class = BlogSerializers

class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializers