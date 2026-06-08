# Movies API - Guia de Publicação no GitHub

## 📦 Preparação do Repositório

### 1. Inicializar Git (se não estiver inicializado)
```bash
cd movies_api
git init
```

### 2. Adicionar todos os arquivos
```bash
git add .
```

### 3. Verificar o que será commitado
```bash
git status
```

## 🔒 Configurar Credenciais Git

### Windows
```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu-email@example.com"
```

### Ou localmente para o repositório
```bash
git config user.name "Seu Nome"
git config user.email "seu-email@example.com"
```

## 📝 Commit Inicial
```bash
git commit -m "Initial commit: Movies API with CRUD, tests, and Docker"
```

## 🌐 Criar Repositório no GitHub

1. Acesse [GitHub.com](https://github.com)
2. Clique no ícone `+` no canto superior direito
3. Selecione "New repository"
4. Preencha os dados:
   - **Repository name**: `movies-api`
   - **Description**: `REST API de banco de dados de filmes com Django`
   - **Public**: Marque como público
   - **Initialize this repository**: Deixe desmarcado (já temos commits locais)
   - **Add .gitignore**: Python (opcional, já temos um)
   - **Add a license**: Escolha uma (ex: MIT)
5. Clique "Create repository"

## 🚀 Enviar para GitHub

### Adicionar origem remota (use a URL do seu repositório)
```bash
git remote add origin https://github.com/seu-usuario/movies-api.git
```

### Verificar origem remota
```bash
git remote -v
```

### Enviar para GitHub (primeira vez)
```bash
git branch -M main
git push -u origin main
```

### Próximos pushes
```bash
git push
```

## 🐳 Publicar no Docker Hub

### 1. Criar Conta no Docker Hub
- Acesse [hub.docker.com](https://hub.docker.com)
- Clique "Sign Up" e crie uma conta
- Anote seu username

### 2. Login no Docker (no terminal)
```bash
docker login
# Forneça seu username e password
```

### 3. Construir a Imagem
```bash
# Substitua "seu-usuario" pelo seu username no Docker Hub
docker build -t seu-usuario/movies-api:1.0.0 .
docker build -t seu-usuario/movies-api:latest .
```

### 4. Publicar Imagens
```bash
docker push seu-usuario/movies-api:1.0.0
docker push seu-usuario/movies-api:latest
```

## ✅ Checklist de Publicação

- [ ] Git configurado com nome e email
- [ ] Repositório criado no GitHub
- [ ] Todos os arquivos com commit
- [ ] Push realizado para main/master
- [ ] README.md completo e bem formatado
- [ ] Arquivo .gitignore presente
- [ ] .env.example com variáveis de exemplo
- [ ] Docker Hub account criado
- [ ] Imagem construída com sucesso
- [ ] Imagem publicada no Docker Hub
- [ ] Documentação revisada

## 📚 Tags no GitHub

### Criar release
```bash
# Criar tag local
git tag -a v1.0.0 -m "Release version 1.0.0"

# Enviar tag para GitHub
git push origin v1.0.0

# Ou enviar todas as tags
git push origin --tags
```

### Criar Release via GitHub
1. Vá para seu repositório
2. Clique em "Releases" na barra lateral
3. Clique "Create a new release"
4. Preencha os detalhes

## 🔄 Workflow Contínuo

### Para atualizações futuras
```bash
# Fazer alterações nos arquivos

# Verificar mudanças
git status

# Adicionar alterações
git add .
# Ou adicione arquivos específicos
git add arquivo.py

# Commit
git commit -m "Descrição clara da mudança"

# Push
git push

# Se precisar atualizar imagem Docker
docker build -t seu-usuario/movies-api:1.0.1 .
docker push seu-usuario/movies-api:1.0.1
```

## 🚨 Dicas Importantes

### Não commitar
- Arquivos `.env` com senhas reais (use `.env.example`)
- Banco de dados (`.db` ou diretórios de dados)
- `__pycache__` e `.pyc` (gerenciados pelo `.gitignore`)
- Diretórios `venv` ou `env`

### Mensagens de commit boas
```
❌ Ruim: "changes"
✅ Bom: "Add movie filtering by genre and year"

❌ Ruim: "fix bugs"
✅ Bom: "Fix validation error in rating field for movies"

❌ Ruim: "update code"
✅ Bom: "Refactor serializers to improve performance"
```

## 🔗 Links Úteis

- [GitHub Help](https://docs.github.com)
- [Git Documentation](https://git-scm.com/doc)
- [Docker Hub Getting Started](https://docs.docker.com/docker-hub/)

## 📞 Suporte

Se tiver problemas:
1. Verifique se Git está instalado: `git --version`
2. Verifique se Docker está instalado: `docker --version`
3. Confirme suas credenciais: `git config --list`
4. Verifique sua conexão de internet
