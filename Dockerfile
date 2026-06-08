FROM python:3.11-slim-bookworm

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Set work directory
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
ENV PIP_NO_CACHE_DIR=1
RUN pip install --upgrade pip setuptools wheel && \
    pip install -r requirements.txt

# Copy project
COPY . .

# Create static and media directories
RUN mkdir -p staticfiles media

# Collect static files
RUN python manage.py collectstatic --noinput --clear

# Run migrations and start server
CMD ["sh", "-c", "python manage.py migrate && gunicorn movies_api.wsgi:application --bind 0.0.0.0:8000"]
