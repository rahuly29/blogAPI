# from django.urls import path
# from .views import BlogListCreateView, BlogDetailView
from rest_framework.routers import DefaultRouter
from .views import BlogViewSet

# urlpatterns = [
#     path('blogs/', BlogListCreateView.as_view(), name='blog-list-create'),
#     path('blogs/<int:pk>/', BlogDetailView.as_view(), name='blog-detail'),
# ]

router = DefaultRouter()
router.register(r'blogs', BlogViewSet)

urlpatterns = router.urls