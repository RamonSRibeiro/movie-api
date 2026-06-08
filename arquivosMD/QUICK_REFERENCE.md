# 🎬 Movies API - Quick Reference

## ⚡ Começar Rápido

### Local (Windows)
```bash
setup.bat
python manage.py runserver
# http://localhost:8000/api/
```

### Docker (Windows)
```bash
docker-setup.bat
# http://localhost:8000/api/
```

### Local (Linux/macOS)
```bash
chmod +x setup.sh && ./setup.sh
source venv/bin/activate
python manage.py runserver
```

### Docker (Linux/macOS)
```bash
chmod +x docker-setup.sh && ./docker-setup.sh
```

---

## 📡 API Endpoints Principais

### Filmes
```
GET    /api/movies/              → Listar
POST   /api/movies/              → Criar
GET    /api/movies/{id}/         → Obter
PATCH  /api/movies/{id}/         → Atualizar
DELETE /api/movies/{id}/         → Deletar
```

### Filtros
```
GET /api/movies/?search=nome
GET /api/movies/active_movies/
GET /api/movies/by_genre/?genre=drama
GET /api/movies/by_year/?year=2023
GET /api/movies/stats/
```

---

## 🧪 Testes

```bash
pytest
pytest --cov=movies tests/
pytest -v tests/test_movies.py::MovieAPITest::test_create_movie
```

Com Docker:
```bash
docker-compose exec api pytest
```

---

## 🐳 Docker Comandos Úteis

```bash
# Iniciar
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar
docker-compose down

# Remover tudo (volumes também)
docker-compose down -v

# Executar comando
docker-compose exec api python manage.py shell

# Criar superusuário
docker-compose exec api python manage.py createsuperuser

# Carregar dados
docker-compose exec api python manage.py shell < load_sample_data.py
```

---

## 💾 Banco de Dados

```bash
# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Ver status das migrações
python manage.py showmigrations

# Reverter última migração
python manage.py migrate movies 0000

# Carregar dados de exemplo
python manage.py shell < load_sample_data.py
```

---

## 👤 Admin Django

```bash
# Criar superusuário
python manage.py createsuperuser

# Acessar
http://localhost:8000/admin/
```

---

## 📚 Documentação

| Arquivo | Conteúdo |
|---------|----------|
| `README.md` | Guia completo |
| `API_DOCUMENTATION.md` | Endpoints detalhados |
| `EXECUTION_GUIDE.md` | Passo-a-passo |
| `PROJECT_SUMMARY.md` | Visão geral do projeto |
| `GITHUB_PUBLISHING_GUIDE.md` | Como publicar |

---

## 🔐 Variáveis de Ambiente

```env
DEBUG=True/False
SECRET_KEY=sua-chave
DB_NAME=movies_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost/db
DB_PORT=5432
ALLOWED_HOSTS=localhost,127.0.0.1
```

---

## 📦 Publicar

### GitHub
```bash
git add .
git commit -m "seu mensagem"
git push
```

### Docker Hub
```bash
docker build -t usuario/movies-api:1.0.0 .
docker push usuario/movies-api:1.0.0
```

---

## 🚨 Troubleshooting Rápido

| Problema | Solução |
|----------|---------|
| "Command not found" (Linux) | Use `python3` ao invés de `python` |
| "Port 5432 already in use" | `docker-compose down -v` e tente novamente |
| "ModuleNotFoundError" | `pip install -r requirements.txt` |
| "Cannot create database" | Certifique-se PostgreSQL está rodando |
| "Docker permission denied" | `sudo usermod -aG docker $USER` |

---

## 📁 Estrutura Essencial

```
movies_api/
├── movies/              # App principal
│   ├── models.py       # Modelo Movie
│   ├── views.py        # Endpoints
│   ├── serializers.py  # Validação
│   └── tests.py        # Testes
├── tests/              # Testes adicionais
├── Dockerfile          # Container
├── docker-compose.yml  # Orquestração
├── requirements.txt    # Dependências
└── manage.py           # CLI
```

---

## ✅ Checklist Final

- [ ] Setup executado (local ou Docker)
- [ ] Testes passando: `pytest`
- [ ] API respondendo: `http://localhost:8000/api/movies/`
- [ ] Admin acessível: `http://localhost:8000/admin/`
- [ ] Dados carregados: `python manage.py shell < load_sample_data.py`
- [ ] Repositório Git criado
- [ ] Imagem Docker publicada

---

## 📞 Links Rápidos

- [Docs Django](https://docs.djangoproject.com/)
- [DRF Docs](https://www.django-rest-framework.org/)
- [Docker Docs](https://docs.docker.com/)
- [GitHub Help](https://docs.github.com/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)

---

**Desenvolvido para fins educacionais** 🎓
