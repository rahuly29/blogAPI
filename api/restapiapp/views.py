from django.shortcuts import render
from django.core.paginator import Paginator
from rest_framework import generics,viewsets
from .models import Blog
from .serializers import BlogSerializers
from django.views.decorators.cache import cache_page


# Create your views here.
class BlogListCreateView(generics.ListCreateAPIView):
    # queryset = Blog.objects.all().order_by('-created_at')
    serializer_class = BlogSerializers


class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    # queryset = Blog.objects.all()
    serializer_class = BlogSerializers

# class BlogViewSet(viewsets.ModelViewSet):
#     queryset = Blog.objects.all().order_by('-created_at')
#     serializer_class = BlogSerializers

@cache_page(60*15)
def home(request):
    blog = Blog.objects.only('id','title','content','created_at').order_by('-created_at')

    paginator = Paginator(blog, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'home.html', {'blogs': page_obj})

def about(request):
    about = Blog.objects.all().order_by('-title')

    paginator = Paginator(about, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'about.html',{'about': page_obj})