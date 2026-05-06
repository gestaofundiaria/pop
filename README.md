# Gestão Fundiária

Aplicação web para gestão fundiária com autenticação segura.

## Instalação

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure o arquivo `.env` com suas variáveis sensíveis:
   ```
   GESTORES_SECRET_KEY=your_super_secret_key_here
   GESTORES_COOKIE_SECURE=1  # 1 para produção HTTPS
   ```

3. Execute a aplicação:
   ```bash
   python app.py
   ```

## Gerenciamento de Usuários

Use o script `manage_users.py` para gerenciar usuários:

- Adicionar usuário: `python manage_users.py add <login> <senha> [email]`
- Listar usuários: `python manage_users.py list`
- Deletar usuário: `python manage_users.py delete <login>`
- Atualizar senha: `python manage_users.py update <login> <nova_senha>`

## Deploy no Render

O projeto está configurado para deploy no Render via `render.yaml`. As variáveis de ambiente são geradas automaticamente.

## Segurança

- Senhas hashed com bcrypt
- Sessões seguras com HttpOnly cookies
- Controle de tentativas de login
- Queries parametrizadas contra SQL Injection
- Separação frontend/backend

## Arquivos Importantes

- `app.py`: Aplicação principal
- `auth.py`: Funções de autenticação
- `users.db`: Banco de dados SQLite (não versionado)
- `.env`: Variáveis de ambiente (não versionado)