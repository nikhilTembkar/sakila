# api/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ActorViewSet, FilmViewSet, CustomerViewSet, CategoryViewSet, CountryViewSet

router = DefaultRouter()
router.register(r'actors', ActorViewSet)
router.register(r'films', FilmViewSet)
router.register(r'customers', CustomerViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'countries', CountryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]