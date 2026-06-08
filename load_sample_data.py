"""
Script para carregar dados de exemplo no banco de dados.
Use: python manage.py shell < load_sample_data.py
"""

from datetime import date
from movies.models import Movie

# Limpar dados antigos
Movie.objects.all().delete()

# Dados de exemplo
sample_movies = [
    {
        'title': 'Inception',
        'description': 'Um ladrão que rouba segredos corporativos através da tecnologia de compartilhamento de sonhos recebe a tarefa inversa de plantar uma ideia.',
        'genre': 'sci-fi',
        'release_date': date(2010, 7, 16),
        'director': 'Christopher Nolan',
        'cast': 'Leonardo DiCaprio, Marion Cotillard, Ellen Page, Tom Hardy',
        'duration_minutes': 148,
        'rating': 8.8,
        'rating_certificate': 'PG-13',
        'language': 'English',
        'budget': 160000000,
        'box_office': 839000000,
        'is_active': True,
    },
    {
        'title': 'Cidade de Deus',
        'description': 'A história da violência de gangues em uma favela do Rio de Janeiro.',
        'genre': 'drama',
        'release_date': date(2002, 1, 17),
        'director': 'Fernando Meirelles',
        'cast': 'Alexandre Rodrigues, Leandro Firmino, Phellipe Haagensen',
        'duration_minutes': 130,
        'rating': 8.6,
        'rating_certificate': 'R',
        'language': 'Português',
        'budget': 3500000,
        'box_office': 28600000,
        'is_active': True,
    },
    {
        'title': 'Toy Story',
        'description': 'Um cowboy e um foguete de brinquedo descobrem o verdadeiro significado da amizade.',
        'genre': 'animation',
        'release_date': date(1995, 11, 19),
        'director': 'John Lasseter',
        'cast': 'Tom Hanks, Tim Allen, Don Rickles',
        'duration_minutes': 81,
        'rating': 8.3,
        'rating_certificate': 'G',
        'language': 'English',
        'budget': 30000000,
        'box_office': 373554033,
        'is_active': True,
    },
    {
        'title': 'Forrest Gump',
        'description': 'A história de vida de um homem de inteligência limitada, mas habilidoso nos esportes, que presencia e influencia eventos históricos.',
        'genre': 'drama',
        'release_date': date(1994, 7, 6),
        'director': 'Robert Zemeckis',
        'cast': 'Tom Hanks, Gary Sinise, Sally Field',
        'duration_minutes': 142,
        'rating': 8.8,
        'rating_certificate': 'PG',
        'language': 'English',
        'budget': 55000000,
        'box_office': 677463987,
        'is_active': True,
    },
    {
        'title': 'The Matrix',
        'description': 'Um hacker descobrimento que sua realidade é uma simulação controlada por máquinas.',
        'genre': 'sci-fi',
        'release_date': date(1999, 3, 30),
        'director': 'Lana Wachowski, Lilly Wachowski',
        'cast': 'Keanu Reeves, Laurence Fishburne, Carrie-Anne Moss',
        'duration_minutes': 136,
        'rating': 8.7,
        'rating_certificate': 'R',
        'language': 'English',
        'budget': 63000000,
        'box_office': 467292250,
        'is_active': True,
    },
]

# Criar filmes
for movie_data in sample_movies:
    movie, created = Movie.objects.get_or_create(
        title=movie_data['title'],
        defaults=movie_data
    )
    if created:
        print(f"✅ Filme criado: {movie.title}")
    else:
        print(f"⚠️ Filme já existe: {movie.title}")

print(f"\n✅ Total de filmes: {Movie.objects.count()}")
