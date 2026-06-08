# Generated migration file for the Movie model

from django.db import migrations, models
import django.core.validators


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Movie',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(help_text='Título do filme', max_length=255, unique=True)),
                ('description', models.TextField(blank=True, help_text='Descrição ou sinopse do filme', null=True)),
                ('genre', models.CharField(choices=[('action', 'Ação'), ('comedy', 'Comédia'), ('drama', 'Drama'), ('horror', 'Terror'), ('sci-fi', 'Ficção Científica'), ('animation', 'Animação'), ('romance', 'Romance'), ('adventure', 'Aventura'), ('thriller', 'Suspense'), ('documentary', 'Documentário'), ('other', 'Outro')], help_text='Gênero do filme', max_length=20)),
                ('release_date', models.DateField(help_text='Data de lançamento')),
                ('director', models.CharField(help_text='Nome do diretor', max_length=255)),
                ('cast', models.TextField(blank=True, help_text='Atores do filme (separados por vírgula)', null=True)),
                ('duration_minutes', models.IntegerField(help_text='Duração em minutos', validators=[django.core.validators.MinValueValidator(1)])),
                ('rating', models.FloatField(help_text='Classificação (0-10)', validators=[django.core.validators.MinValueValidator(0.0), django.core.validators.MaxValueValidator(10.0)])),
                ('rating_certificate', models.CharField(choices=[('G', 'G - Geral'), ('PG', 'PG - Parental Guidance'), ('PG-13', 'PG-13'), ('R', 'R - Restrito'), ('NC-17', 'NC-17')], default='PG', help_text='Classificação etária', max_length=10)),
                ('language', models.CharField(default='Português', help_text='Idioma do filme', max_length=100)),
                ('budget', models.DecimalField(blank=True, decimal_places=2, help_text='Orçamento em dólares', max_digits=15, null=True)),
                ('box_office', models.DecimalField(blank=True, decimal_places=2, help_text='Receita de bilheteria em dólares', max_digits=15, null=True)),
                ('poster_url', models.URLField(blank=True, help_text='URL do pôster do filme', null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('is_active', models.BooleanField(default=True, help_text='Filme ativo no catálogo')),
            ],
            options={
                'verbose_name': 'Filme',
                'verbose_name_plural': 'Filmes',
                'ordering': ['-release_date'],
            },
        ),
        migrations.AddIndex(
            model_name='movie',
            index=models.Index(fields=['title'], name='movies_movi_title_idx'),
        ),
        migrations.AddIndex(
            model_name='movie',
            index=models.Index(fields=['genre'], name='movies_movi_genre_idx'),
        ),
        migrations.AddIndex(
            model_name='movie',
            index=models.Index(fields=['release_date'], name='movies_movi_release_date_idx'),
        ),
    ]
