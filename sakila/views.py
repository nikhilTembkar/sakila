# sakila/views.py
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter

from .models import Film, Customer, Rental, Actor
from .serializers import FilmSerializer, CustomerSerializer, RentalHistorySerializer, ActorSerializer

class FilmViewSet(viewsets.ModelViewSet):
    """
    Provides standard API endpoints for browsing Sakila Films.
    Includes built-in search functionality.
    """
    queryset = Film.objects.all().order_by('title')
    serializer_class = FilmSerializer
    
    # Enable searching by title or description via queries like: /api/films/?search=academy
    filter_backends = [SearchFilter]
    search_fields = ['title', 'description']


class CustomerViewSet(viewsets.ModelViewSet):
    """
    Provides endpoints for Customer profiles, including a custom 
    sub-endpoint to fetch their specific rental logs.
    """
    queryset = Customer.objects.all().order_by('last_name')
    serializer_class = CustomerSerializer

    # Learning concept: A Custom Action! 
    # This builds a dynamic URL endpoint: /api/customers/<id>/rentals/
    @action(detail=True, methods=['get'])
    def rentals(self, request, pk=None):
        customer = self.get_object() # Fetches the specific customer by ID
        
        # Look up their past rentals using reverse relationship or direct filtering
        rentals = Rental.objects.filter(customer=customer).order_by('-rental_date')
        
        # Pass the rentals to our history serializer
        serializer = RentalHistorySerializer(rentals, many=True)
        return Response(serializer.data)

class ActorViewSet(viewsets.ModelViewSet):
    """
    Provides standard API endpoints for browsing Sakila Actors.
    Includes built-in search functionality.
    """
    queryset = Actor.objects.all().order_by('first_name')
    serializer_class = ActorSerializer
    
    # Enable searching by first name or last name via queries like: /api/actors/?search=john
    filter_backends = [SearchFilter]
    search_fields = ['first_name', 'last_name']