# Movies API - Guia Completo de Execução

## 📋 Índice
1. [Setup Inicial](#setup-inicial)
2. [Execução Local](#execução-local)
3. [Execução com Docker](#execução-com-docker)
4. [Testes](#testes)
5. [Publicação](#publicação)
6. [Troubleshooting](#troubleshooting)

---

## Setup Inicial

### Pré-requisitos Globais
- Git
- Python 3.11+
- PostgreSQL (para local)
- Docker e Docker Compose (para containerização)

### Clonar Repositório
```bash
git clone https://github.com/seu-usuario/movies-api.git
cd movies_api
```

---

## Execução Local

### Windows

#### 1. Executar Setup Automático
```bash
setup.bat
```

Este script irá:
- Criar ambiente virtual
- Instalar dependências
- Configurar banco de dados
- Opcionalmente criar superusuário e carregar dados

#### 2. Manual (se preferir)

**Criar ambiente virtual:**
```bash
python -m venv venv
venv\Scripts\activate.bat
```

**Instalar dependências:**
```bash
pip install -r requirements.txt
```

**Configurar variáveis de ambiente:**
```bash
copy .env.local .env
```

**Editar .env (opcional, se tiver PostgreSQL local):**
```env
DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
```

**Executar migrações:**
```bash
python manage.py migrate
```

**Criar superusuário:**
```bash
python manage.py createsuperuser
```

**Executar servidor:**
```bash
python manage.py runserver
```

A API estará em: **http://localhost:8000/api/**

### macOS / Linux

#### 1. Executar Setup Automático
```bash
chmod +x setup.sh
./setup.sh
```

#### 2. Manual

**Ativar ambiente virtual:**
```bash
source venv/bin/activate
```

**Resto segue igual ao Windows, adaptando comandos:**
```bash
python3 manage.py runserver
```

---

## Execução com Docker

### Windows

#### Setup Automático com Docker
```bash
docker-setup.bat
```

Este script irá:
- Verificar Docker e Docker Compose
- Construir imagens
- Iniciar containers
- Executar migrações
- Opcionalmente criar superusuário

#### Manual com Docker

**1. Crie ou edite .env:**
```bash
copy .env.example .env
```

**2. Inicie os containers:**
```bash
docker-compose up -d
```

**3. Verifique logs:**
```bash
docker-compose logs -f
```

**4. Crie superusuário (em outro terminal):**
```bash
docker-compose exec api python manage.py createsuperuser
```

**5. Carregue dados de exemplo (opcional):**
```bash
docker-compose exec api python manage.py shell < load_sample_data.py
```

**Acessos:**
- API: http://localhost:8000/api/
- Admin: http://localhost:8000/admin/
- Database: localhost:5432

### macOS / Linux

```bash
chmod +x docker-setup.sh
./docker-setup.sh
```

Ou execute manualmente (igual ao Windows, adaptando batch para shell).

---

## Testes

### Ambiente Local

**Executar todos os testes:**
```bash
pytest
```

**Com cobertura:**
```bash
pytest --cov=movies tests/
```

**Relatório HTML (gerado em htmlcov/):**
```bash
pytest --cov=movies --cov-report=html tests/
```

**Teste específico:**
```bash
pytest tests/test_movies.py::MovieAPITest::test_create_movie -v
```

### Com Docker

```bash
docker-compose exec api pytest
docker-compose exec api pytest --cov=movies tests/
```

---

## Publicação

### Publicar no GitHub

#### Primeiro Push (se começar do zero)

```bash
git init
git add .
git commit -m "Initial commit: Movies API"

# Criar repositório no GitHub (https://github.com/new)
git remote add origin https://github.com/seu-usuario/movies-api.git
git branch -M main
git push -u origin main
```

#### Próximos Commits
```bash
git add .
git commit -m "Descrição da mudança"
git push
```

### Publicar Imagem no Docker Hub

#### Setup Inicial

```bash
# Criar conta em https://hub.docker.com
docker login
# Forneça suas credenciais
```

#### Build e Push

```bash
# Build
docker build -t seu-usuario/movies-api:1.0.0 .
docker build -t seu-usuario/movies-api:latest .

# Push
docker push seu-usuario/movies-api:1.0.0
docker push seu-usuario/movies-api:latest
```

#### Usar Imagem Publicada

```bash
docker run -p 8000:8000 \
  -e DEBUG=False \
  -e SECRET_KEY=sua-chave-secreta \
  -e DB_HOST=seu-db-host \
  seu-usuario/movies-api:latest
```

---

## Exemplos de Uso da API

### Listar Filmes
```bash
curl http://localhost:8000/api/movies/
```

### Criar Filme
```bash
curl -X POST http://localhost:8000/api/movies/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Novo Filme",
    "genre": "drama",
    "release_date": "2024-01-15",
    "director": "Diretor",
    "duration_minutes": 120,
    "rating": 7.5
  }'
```

### Buscar Filmes
```bash
curl "http://localhost:8000/api/movies/?search=Inception"
```

### Filtrar por Gênero
```bash
curl "http://localhost:8000/api/movies/by_genre/?genre=sci-fi"
```

### Filtrar por Ano
```bash
curl "http://localhost:8000/api/movies/by_year/?year=2023"
```

### Atualizar Filme
```bash
curl -X PATCH http://localhost:8000/api/movies/1/ \
  -H "Content-Type: application/json" \
  -d '{"rating": 9.0}'
```

### Deletar Filme
```bash
curl -X DELETE http://localhost:8000/api/movies/1/
```

---

## Troubleshooting

### PostgreSQL Local

**Erro: "could not connect to database"**

```bash
# Instalar PostgreSQL (Windows)
# Fazer download em: https://www.postgresql.org/download/windows/

# Criar banco (Windows, via pgAdmin ou CMD):
createdb movies_db

# Linux:
sudo -u postgres createdb movies_db
```

**Erro: "FATAL: password authentication failed"**

```bash
# Editar .env com credenciais corretas
DB_USER=seu_usuario_postgres
DB_PASSWORD=sua_senha
```

### Docker

**Erro: "Docker daemon is not running"**

```bash
# Windows: Iniciar Docker Desktop
# Linux: sudo systemctl start docker
```

**Erro: "Connection refused"**

```bash
# Aguarde 10 segundos para o banco iniciar
docker-compose up -d
sleep 10
docker-compose exec api python manage.py migrate
```

**Remover tudo e começar do zero:**

```bash
docker-compose down -v
docker system prune
docker-compose up -d
```

### Python/Dependências

**Erro: "ModuleNotFoundError"**

```bash
# Reative ambiente virtual e reinstale
pip install --upgrade pip
pip install -r requirements.txt
```

**Erro: "Migration problems"**

```bash
# Reset completo (CUIDADO: apaga dados)
python manage.py flush
python manage.py migrate
```

### Variáveis de Ambiente

**Erro: "SECRET_KEY not set"**

```bash
# Certifique-se que .env existe
cp .env.local .env
# E que tem SECRET_KEY definida
```

---

## Estrutura Final do Projeto

```
movies_api/
├── movies_api/
│   ├── settings.py          (Config Django)
│   ├── urls.py              (URLs principais)
│   └── wsgi.py              (WSGI)
├── movies/
│   ├── migrations/
│   ├── models.py            (Modelo Movie)
│   ├── serializers.py       (Serializers DRF)
│   ├── views.py             (ViewSets)
│   ├── urls.py              (URLs app)
│   └── admin.py             (Admin)
├── tests/
│   └── test_movies.py       (Testes)
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .env.local
├── .gitignore
├── README.md                (Instruções gerais)
├── API_DOCUMENTATION.md     (Documentação API)
├── GITHUB_PUBLISHING_GUIDE.md
├── setup.bat/setup.sh
└── docker-setup.bat/docker-setup.sh
```

---

## Checklist de Desenvolvimento

- [ ] Clonar repositório
- [ ] Executar setup (local ou Docker)
- [ ] Testar endpoints da API
- [ ] Executar testes automatizados
- [ ] Editar .env para seus dados
- [ ] Criar superusuário
- [ ] Carregar dados de exemplo
- [ ] Fazer commits no Git
- [ ] Publicar no GitHub
- [ ] Publicar imagem no Docker Hub

---

## Próximos Passos Recomendados

1. **Adicionar autenticação:**
   - djangorestframework-simplejwt
   - Token-based authentication

2. **Adicionar documentação interativa:**
   - drf-spectacular (Swagger/OpenAPI)

3. **Melhorar segurança:**
   - Adicionar rate limiting
   - Validar CORS mais rigorosamente
   - Usar HTTPS em produção

4. **Monitoramento:**
   - Sentry para error tracking
   - Prometheus para métricas

5. **CI/CD:**
   - GitHub Actions
   - Testes automatizados no push
   - Deploy automático

---

**Desenvolvido com ❤️ para fins educacionais**

Para mais informações, consulte [README.md](README.md) e [API_DOCUMENTATION.md](API_DOCUMENTATION.md).
