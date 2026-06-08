"""
Apps configuration for the movies application.
"""
from django.apps import AppConfig


class MoviesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'movies'
    verbose_name = 'Gerenciamento de Filmes'
