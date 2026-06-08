"""
Models for the movies application.
"""
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Movie(models.Model):
    """Movie model representing a movie in the database."""
    
    GENRE_CHOICES = [
        ('action', 'Ação'),
        ('comedy', 'Comédia'),
        ('drama', 'Drama'),
        ('horror', 'Terror'),
        ('sci-fi', 'Ficção Científica'),
        ('animation', 'Animação'),
        ('romance', 'Romance'),
        ('adventure', 'Aventura'),
        ('thriller', 'Suspense'),
        ('documentary', 'Documentário'),
        ('other', 'Outro'),
    ]
    
    RATING_CHOICES = [
        ('G', 'G - Geral'),
        ('PG', 'PG - Parental Guidance'),
        ('PG-13', 'PG-13'),
        ('R', 'R - Restrito'),
        ('NC-17', 'NC-17'),
    ]

    title = models.CharField(
        max_length=255,
        unique=True,
        help_text="Título do filme"
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text="Descrição ou sinopse do filme"
    )
    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES,
        help_text="Gênero do filme"
    )
    release_date = models.DateField(
        help_text="Data de lançamento"
    )
    director = models.CharField(
        max_length=255,
        help_text="Nome do diretor"
    )
    cast = models.TextField(
        blank=True,
        null=True,
        help_text="Atores do filme (separados por vírgula)"
    )
    duration_minutes = models.IntegerField(
        validators=[MinValueValidator(1)],
        help_text="Duração em minutos"
    )
    rating = models.FloatField(
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)],
        help_text="Classificação (0-10)"
    )
    rating_certificate = models.CharField(
        max_length=10,
        choices=RATING_CHOICES,
        default='PG',
        help_text="Classificação etária"
    )
    language = models.CharField(
        max_length=100,
        default='Português',
        help_text="Idioma do filme"
    )
    budget = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        blank=True,
        null=True,
        help_text="Orçamento em dólares"
    )
    box_office = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        blank=True,
        null=True,
        help_text="Receita de bilheteria em dólares"
    )
    poster_url = models.URLField(
        blank=True,
        null=True,
        help_text="URL do pôster do filme"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True, help_text="Filme ativo no catálogo")

    class Meta:
        ordering = ['-release_date']
        verbose_name = 'Filme'
        verbose_name_plural = 'Filmes'
        indexes = [
            models.Index(fields=['title'], name='movies_movi_title_idx'),
            models.Index(fields=['genre'], name='movies_movi_genre_idx'),
            models.Index(fields=['release_date'], name='movies_movi_release_date_idx'),
        ]

    def __str__(self):
        return f"{self.title} ({self.release_date.year})"
