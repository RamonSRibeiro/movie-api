# Documentação da API - Movies Database

## Visão Geral

A **Movies API** é uma aplicação RESTful para gerenciar um banco de dados de filmes. Desenvolvida com Django e Django REST Framework, fornece endpoints completos para operações CRUD e funcionalidades avançadas de filtragem e busca.

## Informações Gerais

- **Base URL**: `http://localhost:8000/api`
- **Formato de resposta**: JSON
- **Autenticação**: Não requerida (pode ser adicionada em produção)
- **Versionamento**: Implementação futura

## Modelos de Dados

### Movie (Filme)

Representa um filme no banco de dados com as seguintes propriedades:

```json
{
  "id": 1,
  "title": "Inception",
  "description": "A complex heist story",
  "genre": "sci-fi",
  "genre_display": "Ficção Científica",
  "release_date": "2010-07-16",
  "director": "Christopher Nolan",
  "cast": "Leonardo DiCaprio, Marion Cotillard",
  "duration_minutes": 148,
  "rating": 8.8,
  "rating_certificate": "PG-13",
  "rating_certificate_display": "PG-13",
  "language": "English",
  "budget": "160000000.00",
  "box_office": "839000000.00",
  "poster_url": null,
  "is_active": true,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

#### Campos

| Campo | Tipo | Descrição | Validação |
|-------|------|-----------|-----------|
| id | Integer | ID único do filme | Read-only |
| title | String | Título do filme | Obrigatório, Único, Max 255 chars |
| description | Text | Sinopse ou descrição | Opcional |
| genre | String | Gênero do filme | Obrigatório, Predefinido |
| release_date | Date | Data de lançamento | Obrigatório |
| director | String | Nome do diretor | Obrigatório, Max 255 chars |
| cast | Text | Elenco (separado por vírgula) | Opcional |
| duration_minutes | Integer | Duração em minutos | Obrigatório, Min 1 |
| rating | Float | Classificação | Obrigatório, 0-10 |
| rating_certificate | String | Classificação etária | Obrigatório, Predefinido |
| language | String | Idioma do filme | Padrão: Português |
| budget | Decimal | Orçamento em dólares | Opcional |
| box_office | Decimal | Receita de bilheteria | Opcional |
| poster_url | URL | Link para o pôster | Opcional |
| is_active | Boolean | Status ativo/inativo | Padrão: true |
| created_at | DateTime | Data de criação | Read-only |
| updated_at | DateTime | Data de atualização | Read-only |

#### Gêneros Disponíveis

```
- action (Ação)
- comedy (Comédia)
- drama (Drama)
- horror (Terror)
- sci-fi (Ficção Científica)
- animation (Animação)
- romance (Romance)
- adventure (Aventura)
- thriller (Suspense)
- documentary (Documentário)
- other (Outro)
```

#### Classificações Etárias

```
- G (Geral)
- PG (Parental Guidance)
- PG-13
- R (Restrito)
- NC-17
```

## Endpoints

### 1. Listar Filmes

#### Request
```
GET /api/movies/
```

#### Query Parameters

| Parâmetro | Tipo | Descrição |
|-----------|------|-----------|
| search | String | Busca por título, diretor, gênero ou elenco |
| ordering | String | Ordena por campo (ex: `-rating`, `title`) |
| page | Integer | Número da página (paginação) |

#### Exemplo
```bash
GET /api/movies/?search=Inception&ordering=-rating&page=1
```

#### Response
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Inception",
      ...
    }
  ]
}
```

---

### 2. Criar Filme

#### Request
```
POST /api/movies/
Content-Type: application/json
```

#### Body
```json
{
  "title": "Novo Filme",
  "description": "Uma descrição interessante",
  "genre": "drama",
  "release_date": "2024-01-15",
  "director": "Diretor Famoso",
  "duration_minutes": 120,
  "rating": 7.5,
  "rating_certificate": "PG",
  "language": "Português"
}
```

#### Response
```
Status: 201 Created
```

```json
{
  "id": 2,
  "title": "Novo Filme",
  ...
}
```

#### Validações
- Title: Obrigatório, único, max 255 caracteres
- Duration: Mínimo 1 minuto
- Rating: Entre 0 e 10
- Genre: Deve ser um dos gêneros predefinidos

---

### 3. Obter Filme Específico

#### Request
```
GET /api/movies/{id}/
```

#### Exemplo
```bash
GET /api/movies/1/
```

#### Response
```
Status: 200 OK
```

```json
{
  "id": 1,
  "title": "Inception",
  ...
}
```

---

### 4. Atualizar Filme (Completo)

#### Request
```
PUT /api/movies/{id}/
Content-Type: application/json
```

#### Body
```json
{
  "title": "Inception - Remastered",
  "description": "Updated description",
  "genre": "sci-fi",
  "release_date": "2010-07-16",
  "director": "Christopher Nolan",
  "duration_minutes": 148,
  "rating": 9.0,
  "rating_certificate": "PG-13"
}
```

#### Response
```
Status: 200 OK
```

---

### 5. Atualizar Filme (Parcial)

#### Request
```
PATCH /api/movies/{id}/
Content-Type: application/json
```

#### Body
```json
{
  "rating": 9.0
}
```

#### Response
```
Status: 200 OK
```

---

### 6. Deletar Filme

#### Request
```
DELETE /api/movies/{id}/
```

#### Response
```
Status: 204 No Content
```

---

### 7. Listar Filmes Ativos

#### Request
```
GET /api/movies/active_movies/
```

#### Response
```
Status: 200 OK
```

```json
[
  {
    "id": 1,
    "title": "Inception",
    "is_active": true,
    ...
  }
]
```

---

### 8. Filtrar por Gênero

#### Request
```
GET /api/movies/by_genre/?genre=drama
```

#### Query Parameters

| Parâmetro | Tipo | Obrigatório |
|-----------|------|------------|
| genre | String | Sim |

#### Response
```
Status: 200 OK
```

```json
[
  {
    "id": 2,
    "title": "Filme Drama",
    "genre": "drama",
    ...
  }
]
```

---

### 9. Filtrar por Ano

#### Request
```
GET /api/movies/by_year/?year=2023
```

#### Query Parameters

| Parâmetro | Tipo | Obrigatório |
|-----------|------|------------|
| year | Integer | Sim |

#### Response
```
Status: 200 OK
```

```json
[
  {
    "id": 3,
    "title": "Filme 2023",
    "release_date": "2023-06-15",
    ...
  }
]
```

---

### 10. Alternar Status Ativo/Inativo

#### Request
```
POST /api/movies/{id}/toggle_active/
```

#### Response
```
Status: 200 OK
```

```json
{
  "message": "Filme ativado",
  "movie": {
    "id": 1,
    "title": "Inception",
    "is_active": false,
    ...
  }
}
```

---

### 11. Obter Estatísticas

#### Request
```
GET /api/movies/stats/
```

#### Response
```
Status: 200 OK
```

```json
{
  "total_movies": 5,
  "active_movies": 4,
  "inactive_movies": 1
}
```

---

## Códigos de Status HTTP

| Código | Significado |
|--------|------------|
| 200 | OK - Requisição bem-sucedida |
| 201 | Created - Recurso criado com sucesso |
| 204 | No Content - Recurso deletado com sucesso |
| 400 | Bad Request - Erro nos parâmetros ou validação |
| 404 | Not Found - Recurso não encontrado |
| 500 | Server Error - Erro interno do servidor |

## Tratamento de Erros

### Erro de Validação
```json
{
  "rating": ["A classificação deve estar entre 0 e 10."]
}
```

### Recurso Não Encontrado
```json
{
  "detail": "Not found."
}
```

### Erro de Servidor
```json
{
  "detail": "Internal server error"
}
```

## Exemplos de Uso

### cURL

#### Criar filme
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

#### Buscar filmes
```bash
curl http://localhost:8000/api/movies/?search=Inception
```

#### Atualizar filme
```bash
curl -X PATCH http://localhost:8000/api/movies/1/ \
  -H "Content-Type: application/json" \
  -d '{"rating": 9.0}'
```

### JavaScript/Fetch

```javascript
// Listar filmes
fetch('http://localhost:8000/api/movies/')
  .then(response => response.json())
  .then(data => console.log(data));

// Criar filme
fetch('http://localhost:8000/api/movies/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    title: 'Novo Filme',
    genre: 'drama',
    release_date: '2024-01-15',
    director: 'Diretor',
    duration_minutes: 120,
    rating: 7.5
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

### Python/Requests

```python
import requests

# Listar filmes
response = requests.get('http://localhost:8000/api/movies/')
print(response.json())

# Criar filme
data = {
    'title': 'Novo Filme',
    'genre': 'drama',
    'release_date': '2024-01-15',
    'director': 'Diretor',
    'duration_minutes': 120,
    'rating': 7.5
}
response = requests.post('http://localhost:8000/api/movies/', json=data)
print(response.status_code, response.json())
```

## Paginação

A API usa paginação por padrão com 10 itens por página.

```json
{
  "count": 50,
  "next": "http://localhost:8000/api/movies/?page=2",
  "previous": null,
  "results": [...]
}
```

Para acessar diferentes páginas:
```
GET /api/movies/?page=2
GET /api/movies/?page=3
```

## Filtros e Busca

### Campos de Busca
A busca é realizada nos seguintes campos:
- title
- director
- genre
- cast

### Exemplo
```bash
GET /api/movies/?search=Nolan
```

### Ordenação
Campos disponíveis para ordenação:
- title
- release_date
- rating

### Exemplo
```bash
GET /api/movies/?ordering=-rating  # Descendente
GET /api/movies/?ordering=title    # Ascendente
```

---

**Versão**: 1.0.0  
**Última atualização**: 2024-01-15
