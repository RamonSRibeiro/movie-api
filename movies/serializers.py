"""
Serializers for the movies application.
"""
from rest_framework import serializers
from .models import Movie


class MovieSerializer(serializers.ModelSerializer):
    """Serializer for Movie model."""
    
    genre_display = serializers.CharField(source='get_genre_display', read_only=True)
    rating_certificate_display = serializers.CharField(source='get_rating_certificate_display', read_only=True)

    class Meta:
        model = Movie
        fields = [
            'id',
            'title',
            'description',
            'genre',
            'genre_display',
            'release_date',
            'director',
            'cast',
            'duration_minutes',
            'rating',
            'rating_certificate',
            'rating_certificate_display',
            'language',
            'budget',
            'box_office',
            'poster_url',
            'is_active',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_rating(self, value):
        """Validate that rating is between 0 and 10."""
        if not 0 <= value <= 10:
            raise serializers.ValidationError("A classificação deve estar entre 0 e 10.")
        return value

    def validate_duration_minutes(self, value):
        """Validate that duration is positive."""
        if value <= 0:
            raise serializers.ValidationError("A duração deve ser maior que 0 minutos.")
        return value

    def validate_title(self, value):
        """Validate that title is not empty."""
        if not value.strip():
            raise serializers.ValidationError("O título não pode estar vazio.")
        return value.strip()


class MovieCreateUpdateSerializer(MovieSerializer):
    """Extended serializer for create and update operations."""
    
    class Meta(MovieSerializer.Meta):
        pass
