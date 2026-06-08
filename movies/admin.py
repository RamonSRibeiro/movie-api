"""
Admin configuration for the movies application.
"""
from django.contrib import admin
from .models import Movie


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    """Admin interface for Movie model."""
    
    list_display = ('title', 'genre', 'release_date', 'director', 'rating', 'is_active', 'created_at')
    list_filter = ('genre', 'is_active', 'release_date', 'rating_certificate')
    search_fields = ('title', 'director', 'cast')
    ordering = ('-release_date',)
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('title', 'description', 'genre', 'release_date')
        }),
        ('Elenco e Criação', {
            'fields': ('director', 'cast', 'language')
        }),
        ('Duração e Classificação', {
            'fields': ('duration_minutes', 'rating', 'rating_certificate')
        }),
        ('Financeiro', {
            'fields': ('budget', 'box_office'),
            'classes': ('collapse',)
        }),
        ('Mídia', {
            'fields': ('poster_url',),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at')
