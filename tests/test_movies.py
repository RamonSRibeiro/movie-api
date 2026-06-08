"""
Tests for the movies application.
"""
import pytest
from django.test import TestCase, Client
from django.urls import reverse
from datetime import date
from rest_framework import status
from rest_framework.test import APIClient

from .models import Movie


class MovieModelTest(TestCase):
    """Test cases for Movie model."""

    def setUp(self):
        """Set up test fixtures."""
        self.movie = Movie.objects.create(
            title='Test Movie',
            description='A test movie for testing',
            genre='sci-fi',
            release_date=date(2023, 1, 1),
            director='Test Director',
            duration_minutes=120,
            rating=8.5,
            language='English'
        )

    def test_movie_creation(self):
        """Test creating a movie."""
        self.assertEqual(self.movie.title, 'Test Movie')
        self.assertEqual(self.movie.genre, 'sci-fi')
        self.assertTrue(self.movie.is_active)

    def test_movie_string_representation(self):
        """Test movie string representation."""
        expected_str = f"{self.movie.title} (2023)"
        self.assertEqual(str(self.movie), expected_str)

    def test_duplicate_title_validation(self):
        """Test that duplicate titles are not allowed."""
        with self.assertRaises(Exception):
            Movie.objects.create(
                title='Test Movie',
                genre='drama',
                release_date=date(2023, 2, 1),
                director='Another Director',
                duration_minutes=100,
                rating=7.0,
            )

    def test_movie_ordering(self):
        """Test movies are ordered by release date descending."""
        movie2 = Movie.objects.create(
            title='Newer Movie',
            genre='action',
            release_date=date(2024, 1, 1),
            director='Director 2',
            duration_minutes=110,
            rating=7.5,
        )
        movies = Movie.objects.all()
        self.assertEqual(movies[0].id, movie2.id)


class MovieAPITest(TestCase):
    """Test cases for Movie API endpoints."""

    def setUp(self):
        """Set up test fixtures and client."""
        self.client = APIClient()
        self.movie_data = {
            'title': 'Test API Movie',
            'description': 'A movie for API testing',
            'genre': 'drama',
            'release_date': '2023-06-15',
            'director': 'API Test Director',
            'duration_minutes': 145,
            'rating': 8.0,
            'language': 'Portuguese',
        }
        self.movie = Movie.objects.create(**self.movie_data)

    def test_list_movies(self):
        """Test listing all movies."""
        response = self.client.get(reverse('movie-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreater(len(response.data['results']), 0)

    def test_retrieve_movie(self):
        """Test retrieving a specific movie."""
        response = self.client.get(reverse('movie-detail', args=[self.movie.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Test API Movie')

    def test_create_movie(self):
        """Test creating a movie."""
        new_movie_data = {
            'title': 'New Test Movie',
            'genre': 'action',
            'release_date': '2024-01-01',
            'director': 'New Director',
            'duration_minutes': 130,
            'rating': 7.5,
        }
        response = self.client.post(reverse('movie-list'), new_movie_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], 'New Test Movie')

    def test_update_movie(self):
        """Test updating a movie."""
        updated_data = {'rating': 9.0}
        response = self.client.patch(
            reverse('movie-detail', args=[self.movie.id]),
            updated_data
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['rating'], 9.0)

    def test_delete_movie(self):
        """Test deleting a movie."""
        response = self.client.delete(reverse('movie-detail', args=[self.movie.id]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Movie.objects.filter(id=self.movie.id).exists())

    def test_active_movies_filter(self):
        """Test filtering active movies."""
        Movie.objects.create(
            title='Inactive Movie',
            genre='horror',
            release_date='2023-01-01',
            director='Director',
            duration_minutes=100,
            rating=6.0,
            is_active=False,
        )
        response = self.client.get(reverse('movie-active_movies'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Should only return active movies
        for movie in response.data:
            self.assertTrue(movie['is_active'])

    def test_filter_by_genre(self):
        """Test filtering movies by genre."""
        response = self.client.get(reverse('movie-by_genre'), {'genre': 'drama'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreater(len(response.data), 0)

    def test_filter_by_year(self):
        """Test filtering movies by year."""
        response = self.client.get(reverse('movie-by_year'), {'year': '2023'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_toggle_active_status(self):
        """Test toggling active status of a movie."""
        initial_status = self.movie.is_active
        response = self.client.post(reverse('movie-toggle_active', args=[self.movie.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.movie.refresh_from_db()
        self.assertNotEqual(self.movie.is_active, initial_status)

    def test_search_movies(self):
        """Test searching movies."""
        response = self.client.get(reverse('movie-list'), {'search': 'Test'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreater(len(response.data['results']), 0)

    def test_invalid_rating(self):
        """Test validation of invalid ratings."""
        invalid_data = self.movie_data.copy()
        invalid_data['title'] = 'Invalid Rating Movie'
        invalid_data['rating'] = 11.0
        response = self.client.post(reverse('movie-list'), invalid_data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_invalid_duration(self):
        """Test validation of invalid duration."""
        invalid_data = self.movie_data.copy()
        invalid_data['title'] = 'Invalid Duration Movie'
        invalid_data['duration_minutes'] = -10
        response = self.client.post(reverse('movie-list'), invalid_data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
