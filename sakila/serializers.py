# movie_api/serializers.py
from rest_framework import serializers
from .models import Film, Customer, Rental, Actor

class FilmSerializer(serializers.ModelSerializer):
    # We can add custom fields, like formatting the rental rate nicely
    rental_rate_display = serializers.SerializerMethodField()

    class Meta:
        model = Film
        # Choose the exact fields you want to expose via JSON
        fields = ['film_id', 'title', 'description', 'release_year', 'rating', 'rental_rate', 'rental_rate_display']

    def get_rental_rate_display(self, obj):
        return f"${obj.rental_rate}"


class RentalHistorySerializer(serializers.ModelSerializer):
    # This serializer helps nest rental logs cleanly inside the customer response
    film_title = serializers.CharField(source='inventory.film.title', read_only=True)

    class Meta:
        model = Rental
        fields = ['rental_id', 'rental_date', 'return_date', 'film_title']


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['customer_id', 'first_name', 'last_name', 'email', 'active']

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['first_name', 'last_name']