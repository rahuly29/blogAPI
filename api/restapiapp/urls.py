from django.urls import path
from .views import BlogListCreateView, BlogDetailView
# from rest_framework.routers import DefaultRouter
# from .views import BlogViewSet
from .views import home,about

urlpatterns = [
    path('blogs/', BlogListCreateView.as_view(), name='blog-list-create'),
    path('blogs/<int:pk>/', BlogDetailView.as_view(), name='blog-detail'),
    path('home/', home),
    path('about/', about)
]

# router = DefaultRouter()
# router.register(r'blogs', BlogViewSet)
# router.register(r'home', )

# urlpatterns = router.urls