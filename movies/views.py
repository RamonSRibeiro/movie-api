"""
Views for the movies application.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django.shortcuts import get_object_or_404

from .models import Movie
from .serializers import MovieSerializer, MovieCreateUpdateSerializer


class MovieViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Movie model.
    
    Provides CRUD operations and additional actions for movies:
    - list: List all movies
    - create: Create a new movie
    - retrieve: Get a specific movie
    - update: Update a movie (full update)
    - partial_update: Partial update of a movie
    - destroy: Delete a movie
    - active_movies: List only active movies
    - by_genre: Filter movies by genre
    - by_year: Filter movies by release year
    """
    
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title', 'director', 'genre', 'cast']
    ordering_fields = ['title', 'release_date', 'rating']
    ordering = ['-release_date']

    def get_serializer_class(self):
        """Use different serializer for create/update operations."""
        if self.action in ['create', 'update', 'partial_update']:
            return MovieCreateUpdateSerializer
        return MovieSerializer

    @action(detail=False, methods=['get'])
    def active_movies(self, request):
        """Get only active movies."""
        movies = self.queryset.filter(is_active=True)
        serializer = self.get_serializer(movies, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'])
    def by_genre(self, request):
        """Filter movies by genre."""
        genre = request.query_params.get('genre', None)
        if genre:
            movies = self.queryset.filter(genre=genre, is_active=True)
            serializer = self.get_serializer(movies, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(
            {'error': 'Genre parameter is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    @action(detail=False, methods=['get'])
    def by_year(self, request):
        """Filter movies by release year."""
        year = request.query_params.get('year', None)
        if year:
            try:
                year = int(year)
                movies = self.queryset.filter(
                    release_date__year=year,
                    is_active=True
                )
                serializer = self.get_serializer(movies, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except ValueError:
                return Response(
                    {'error': 'Year must be a valid integer'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        return Response(
            {'error': 'Year parameter is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    @action(detail=True, methods=['post'])
    def toggle_active(self, request, pk=None):
        """Toggle the active status of a movie."""
        movie = self.get_object()
        movie.is_active = not movie.is_active
        movie.save()
        serializer = self.get_serializer(movie)
        return Response(
            {
                'message': f"Filme {'ativado' if movie.is_active else 'desativado'}",
                'movie': serializer.data
            },
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Get statistics about movies."""
        total_movies = self.queryset.count()
        active_movies = self.queryset.filter(is_active=True).count()
        avg_rating = self.queryset.values('rating').aggregate(avg_rating=None)
        
        return Response({
            'total_movies': total_movies,
            'active_movies': active_movies,
            'inactive_movies': total_movies - active_movies,
        }, status=status.HTTP_200_OK)
