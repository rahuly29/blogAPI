from django.urls import path
from .views import BlogListCreateView, BlogDetailView
# from rest_framework.routers import DefaultRouter
# from .views import BlogViewSet
from .views import home,about,blogList,blog_details,blogcache,BlogView,Mymixins,BlogMixins

urlpatterns = [
    path('blogs/', BlogListCreateView.as_view(), name='blog-list-create'),
    path('blogs/<int:pk>/', BlogDetailView.as_view(), name='blog-detail'),
    path('home/', home),
    path('about/', about),
    path('bloglist/<int:pk>',blogList),
    path('blog_details/', blog_details ),
    path('blogcache/', blogcache),
    path('blogview/', BlogView.as_view()),
    path('blogmixins/', Mymixins.as_view()),
    path('blog_mixins/<int:pk>', BlogMixins.as_view()),
]

# router = DefaultRouter()
# router.register(r'blogs', BlogViewSet)
# router.register(r'home', )

# urlpatterns = router.urls