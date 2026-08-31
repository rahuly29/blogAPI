from django.shortcuts import render
from django.core.paginator import Paginator
from django.core.cache import cache
from rest_framework import generics,viewsets,status,mixins
from .models import Blog
from .serializers import BlogSerializers
from .paginations import BlogPagination
from django.views.decorators.cache import cache_page
from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView


# Create your views here.
class Mymixins(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializers

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)

class BlogMixins(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializers

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)

    

class BlogListCreateView(generics.ListCreateAPIView):
    queryset = Blog.objects.all().order_by('-created_at')
    serializer_class = BlogSerializers
    pagination_class = BlogPagination


class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    # queryset = Blog.objects.all()
    serializer_class = BlogSerializers

# class BlogViewSet(viewsets.ModelViewSet):
#     queryset = Blog.objects.all().order_by('-created_at')
#     serializer_class = BlogSerializers

# @cache_page(60*15)
def home(request):
    cache.set("home_test", "DJANGO_TEST", 300)

    value = cache.get("home_test")

    return HttpResponse(f"Value: {value}")
    # print("HOME VIEW CALLED")
    # page_number = request.GET.get('page', 1)

    # cache_key = f"blogs_page_{page_number}"

    # page_obj = cache.get(cache_key)

    # if page_obj is None:
    #     print("DATABASE")
    #     blog = Blog.objects.only('id','title','content','created_at').order_by('-created_at')

    #     paginator = Paginator(blog, 2)
    #     page_number = request.GET.get('page')
    #     page_obj = paginator.get_page(page_number)

    #     cache.set(cache_key, page_obj, 300)
    #     source = 'Database'
    # else:
    #     print('Redis')
    #     source = 'Redis'

    # return render(request, 'home.html', {'blogs': page_obj,'source': source})

def about(request):
    about = Blog.objects.all().order_by('-title')

    paginator = Paginator(about, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'about.html',{'about': page_obj})

@api_view(['GET','DELETE','PUT','PATCH'])
def blogList(request, pk):
    try:
        blogs = Blog.objects.get(pk=pk)
    except Blog.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        Serializer = BlogSerializers(blogs)
        return Response(Serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'DELETE':
        blogs.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    elif request.method == 'PUT':
        Serializer = BlogSerializers(blogs,data = request.data)
        if Serializer.is_valid():
            Serializer.save()
            return Response(Serializer.data,status=status.HTTP_200_OK)
        return Response(Serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'PATCH':
        Serializer = BlogSerializers(blogs,data = request.data,partial=True)
        if Serializer.is_valid():
            Serializer.save()
            return Response(Serializer.data,status=status.HTTP_200_OK)
        return Response(Serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    


@api_view(['GET','POST'])
def blog_details(request):
    try:
        blog = Blog.objects.all().order_by('-created_at')
    except Blog.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        Serializer = BlogSerializers(blog, many=True)
        return Response(Serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        Serializer = BlogSerializers(data = request.data)
        if Serializer.is_valid():
            Serializer.save()
            return Response(Serializer.data,status=status.HTTP_201_CREATED)
        return Response(Serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def blogcache(request):
    cache_key = 'all_blog'

    cached_data = cache.get(cache_key)

    if cached_data:
        print('Cache data')
        return Response(cached_data,status=status.HTTP_200_OK)

    blogs = Blog.objects.all().order_by('-created_at')
    print('db data')
    serializer = BlogSerializers(blogs, many=True)

    cache.set(
        cache_key,
        serializer.data,
        timeout=60*1
    )
    return Response(serializer.data,status=status.HTTP_200_OK)


class BlogView(APIView):
    def get(self, request):
        blog = Blog.objects.filter(title__startswith='T')
        serializer = BlogSerializers(blog, many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)
        