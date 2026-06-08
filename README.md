# Movies API - Banco de Dados de Filmes

Uma API RESTful desenvolvida com Django e Django REST Framework para gerenciar um banco de dados de filmes. O projeto contempla operações CRUD completas, testes automatizados e está pronto para ser containerizado com Docker.

## 🎬 Descrição do Projeto

A **Movies API** é uma aplicação backend que permite:

- ✅ Cadastro, leitura, atualização e exclusão de filmes (CRUD)
- ✅ Filtros avançados por gênero, ano de lançamento e status
- ✅ Busca por título, diretor e elenco
- ✅ Estatísticas sobre o catálogo
- ✅ Gerenciamento de status ativo/inativo
- ✅ Interface administrativa do Django
- ✅ Testes automatizados completos
- ✅ Documentação com Swagger/OpenAPI (opcional)
- ✅ Containerização com Docker

## 📋 Requisitos

### Pré-requisitos
- Python 3.11+
- PostgreSQL 13+
- Docker (opcional, para containerização)
- Docker Compose (opcional, para orquestração de containers)

### Dependências Python
Todas as dependências estão listadas em `requirements.txt`:
- Django 4.2.7
- djangorestframework 3.14.0
- django-cors-headers 4.3.1
- psycopg2-binary 2.9.9
- python-decouple 3.8
- pytest 7.4.3
- pytest-django 4.7.0
- Pillow 10.1.0
- gunicorn 21.2.0

## 🚀 Instalação e Configuração

### Opção 1: Instalação Local

#### 1. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/movies-api.git
cd movies_api
```

#### 2. Criar ambiente virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

#### 4. Configurar variáveis de ambiente
```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar o arquivo .env com suas configurações
# No Windows:
copy .env.example .env
```

**Conteúdo do `.env`:**
```env
DEBUG=True
SECRET_KEY=sua-chave-secreta-aqui
DB_NAME=movies_db
DB_USER=postgres
DB_PASSWORD=sua-senha
DB_HOST=localhost
DB_PORT=5432
ALLOWED_HOSTS=localhost,127.0.0.1
```

#### 5. Configurar banco de dados
```bash
# Criar banco de dados PostgreSQL
createdb movies_db

# Executar migrações
python manage.py migrate

# Criar superusuário (admin)
python manage.py createsuperuser
```

#### 6. Executar o servidor
```bash
python manage.py runserver
```

A API estará disponível em: `http://localhost:8000/api/`
Admin em: `http://localhost:8000/admin/`

> Observação: a raiz `http://localhost:8000/` não possui rota definida e retorna `Page not found`. Use sempre `http://localhost:8000/api/` para acessar a API.

### Opção 2: Instalação com Docker

#### 1. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/movies-api.git
cd movies_api
```

#### 2. Configurar variáveis de ambiente
```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar com suas configurações desejadas
```

#### 3. Executar com Docker Compose
```bash
# Construir imagens e iniciar containers
docker-compose up -d

# Ver logs
docker-compose logs -f

# Criar superusuário (execute em outro terminal)
docker-compose exec api python manage.py createsuperuser
```

#### 4. Acessar a API
- API: http://localhost:8000/api/
- Admin: http://localhost:8000/admin/
- Banco de dados: localhost:5432

#### 5. Parar os containers
```bash
docker-compose down

# Parar e remover volumes (dados)
docker-compose down -v
```

## 📚 Endpoints da API

### Base URL
```
http://localhost:8000/api/
```

### Filmes - Listar Todos
```
GET /api/movies/
```

**Exemplo de Resposta:**
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Inception",
      "description": "Um filme sobre sonhos",
      "genre": "sci-fi",
      "genre_display": "Ficção Científica",
      "release_date": "2010-07-16",
      "director": "Christopher Nolan",
      "duration_minutes": 148,
      "rating": 8.8,
      "rating_certificate": "PG-13",
      "language": "English",
      "is_active": true,
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

### Filmes - Criar
```
POST /api/movies/
Content-Type: application/json

{
  "title": "Novo Filme",
  "description": "Descrição do filme",
  "genre": "drama",
  "release_date": "2024-01-15",
  "director": "Diretor",
  "duration_minutes": 120,
  "rating": 7.5,
  "rating_certificate": "PG",
  "language": "Português",
  "is_active": true
}
```

### Filmes - Obter Específico
```
GET /api/movies/{id}/
```

### Filmes - Atualizar
```
PUT /api/movies/{id}/
```

### Filmes - Atualização Parcial
```
PATCH /api/movies/{id}/
```

### Filmes - Deletar
```
DELETE /api/movies/{id}/
```

### Filmes Ativos
```
GET /api/movies/active_movies/
```

### Filtrar por Gênero
```
GET /api/movies/by_genre/?genre=drama
```

### Filtrar por Ano
```
GET /api/movies/by_year/?year=2023
```

### Alternar Status Ativo/Inativo
```
POST /api/movies/{id}/toggle_active/
```

### Estatísticas
```
GET /api/movies/stats/
```

### Buscar Filmes
```
GET /api/movies/?search=Inception
```

### Ordenar Filmes
```
GET /api/movies/?ordering=-rating
```

## 🧪 Testes

### Executar todos os testes
```bash
# Local
pytest

# Com cobertura
pytest --cov=movies tests/

# Com relatório HTML
pytest --cov=movies --cov-report=html tests/
```

### Executar testes específicos
```bash
# Apenas testes de modelo
pytest tests/test_movies.py::MovieModelTest -v

# Apenas testes de API
pytest tests/test_movies.py::MovieAPITest -v

# Teste específico
pytest tests/test_movies.py::MovieAPITest::test_create_movie -v
```

### Com Docker
```bash
docker-compose exec api pytest
docker-compose exec api pytest --cov=movies tests/
```

## 🐳 Publicação no Docker Hub

### 1. Criar conta no Docker Hub
- Acesse [Docker Hub](https://hub.docker.com/)
- Crie uma conta gratuita
- Anote seu username

### 2. Login no Docker
```bash
docker login

# Forneça seu username e password
```

### 3. Construir imagem
```bash
# Tag a imagem com seu username
docker build -t seu-username/movies-api:1.0.0 .

# Ou com latest
docker build -t seu-username/movies-api:latest .
```

### 4. Publicar no Docker Hub
```bash
# Push para Docker Hub
docker push seu-username/movies-api:1.0.0
docker push seu-username/movies-api:latest
```

### 5. Usar imagem publicada
```bash
# Puxar imagem
docker pull seu-username/movies-api:1.0.0

# Executar container
docker run -p 8000:8000 \
  -e DEBUG=False \
  -e DB_HOST=seu-db-host \
  seu-username/movies-api:1.0.0
```

## 📁 Estrutura do Projeto

```
movies_api/
├── movies_api/              # Configuração do projeto
│   ├── __init__.py
│   ├── settings.py         # Configurações Django
│   ├── urls.py             # URLs principais
│   └── wsgi.py             # WSGI para produção
├── movies/                  # App de filmes
│   ├── migrations/         # Migrações do banco
│   ├── __init__.py
│   ├── admin.py            # Configuração admin
│   ├── apps.py             # Configuração app
│   ├── models.py           # Modelos (Movie)
│   ├── serializers.py      # Serializers DRF
│   ├── urls.py             # URLs do app
│   └── views.py            # Views/ViewSets
├── tests/                   # Testes
│   ├── __init__.py
│   ├── conftest.py         # Configuração pytest
│   └── test_movies.py      # Testes da API
├── .env.example            # Exemplo de variáveis
├── .env.local              # Variáveis locais
├── .gitignore              # Git ignore
├── .dockerignore           # Docker ignore
├── Dockerfile              # Dockerfile
├── docker-compose.yml      # Docker Compose
├── manage.py               # Django CLI
├── requirements.txt        # Dependências
└── README.md               # Este arquivo
```

## 🔐 Segurança

### Para Desenvolvimento
- Use `DEBUG=True` e a chave secreta padrão
- Banco em `localhost`

### Para Produção
1. **Alterar SECRET_KEY**
```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

2. **Configurar ALLOWED_HOSTS**
```env
ALLOWED_HOSTS=seu-dominio.com,www.seu-dominio.com
```

3. **HTTPS**
- Use certificados SSL/TLS
- Configure `SECURE_SSL_REDIRECT=True`

4. **Banco de dados**
- Mude a senha padrão
- Use credenciais seguras

## 🛠️ Problemas Comuns

### Erro de conexão com banco
```
ERRO: could not connect to database

Solução:
- Verifique se PostgreSQL está rodando
- Verifique credenciais em .env
- Crie o banco: createdb movies_db
```

### Erro "ModuleNotFoundError"
```
Solução:
- Ative o ambiente virtual
- Instale dependências: pip install -r requirements.txt
```

### Erro de migração
```
Solução:
- Execute: python manage.py migrate
- Com Docker: docker-compose exec api python manage.py migrate
```

### Permissão negada em Docker
```
Solução (Linux):
- Execute com sudo: sudo docker-compose up
- Ou adicione seu usuário ao grupo docker: 
  sudo usermod -aG docker $USER
```

## 📖 Recursos Adicionais

- [Documentação Django](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [PostgreSQL Documentação](https://www.postgresql.org/docs/)
- [Docker Documentação](https://docs.docker.com/)

## 👨‍💻 Desenvolvedor

Desenvolvido como projeto educacional para aplicar conceitos de:
- Desenvolvimento de APIs RESTful
- Banco de dados relacionais
- Containerização com Docker
- Testes automatizados
- Boas práticas de engenharia de software

## 📝 Licença

Este projeto é fornecido como material educacional.

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique a seção de Problemas Comuns
2. Consulte a documentação oficial
3. Abra uma issue no GitHub

---

**Última atualização:** 2024-01-15
