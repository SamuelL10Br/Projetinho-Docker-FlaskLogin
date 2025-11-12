# Flask Login + MySQL (Docker)

Projeto base para autenticação simples (registro, login e logout) com Flask, SQLAlchemy e MySQL em contêiner.

## Pré-requisitos
- **Docker Desktop** instalado e em execução (Windows/Mac/Linux)
- Porta **5000** livre para a aplicação e **8080** para o phpMyAdmin

## Como rodar
1. Baixe/extraia este projeto.
2. No terminal, vá até a pasta do projeto:
   ```bash
   cd flask-login-app
   ```
3. Crie e suba os serviços:
   ```bash
   docker compose build
   docker compose up -d
   ```
4. Acesse:
   - App Flask: http://localhost:5000
   - phpMyAdmin: http://localhost:8080  (servidor `db`, user `root`, senha `senha`)

> A aplicação cria as tabelas automaticamente na primeira execução.

## Estrutura
- `app/` código Flask (factory, modelos e rotas)
- `templates/` páginas HTML
- `docker-compose.yml` MySQL + phpMyAdmin + Web
- `.env` variáveis de ambiente (SECRET_KEY, DATABASE_URL)

## Variáveis de ambiente
No `.env`:
```
SECRET_KEY=troque-esta-chave
DATABASE_URL=mysql+pymysql://root:senha@db:3306/flaskdb
```

## Comandos úteis
```bash
docker compose logs -f web      # logs da app
docker compose logs -f db       # logs do MySQL
docker compose down             # derruba os serviços
docker compose down -v          # derruba e remove volumes (apaga banco)
```

## Erros comuns
- **Porta 3306 ocupada**: pare outro MySQL local ou troque a porta mapeada no compose.
- **phpMyAdmin não conecta**: verifique se o serviço `db` está `healthy`.
- **ImportError**: rode `docker compose build` novamente após alterar deps.

## Segurança
Este projeto é educacional. Para produção:
- Use variáveis de ambiente seguras e rotacione secret keys.
- Adicione CSRF, rate limiting, e HTTPS atrás de um proxy.
```
