# Core Digital Aragão R06

Versão R06 com arquitetura pública + admin + cliente + módulo real interno.

## O que entrega
- site público premium
- login para admin e cliente
- painel admin separado
- área do cliente separada
- engine básica de módulos
- módulo financeiro real em `/modulos/financeiro`
- banco de dados central
- pronto para GitHub e Render

## Logins demo
### Admin
- admin@digitalaragao.com
- 123456

### Cliente
- cliente@digitalaragao.com
- 123456

## Rodar localmente
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Deploy Render
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn wsgi:app`
