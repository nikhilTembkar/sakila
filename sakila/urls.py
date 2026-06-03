# movie_api/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FilmViewSet, CustomerViewSet, ActorViewSet

# Register our ViewSets with the DefaultRouter
router = DefaultRouter()
router.register(r'films', FilmViewSet, basename='film')
router.register(r'customers', CustomerViewSet, basename='customer')
router.register(r'actors', ActorViewSet, basename='actor')

urlpatterns = [
    path('', include(router.urls)),
]