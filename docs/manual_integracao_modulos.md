# Manual de integração de módulos

## Padrão oficial
1. Criar pasta do módulo em `app/modules/nome_do_modulo/`
2. Criar `routes.py`
3. Registrar o blueprint no `create_app()`
4. Cadastrar o módulo na tabela `modules`
5. Ativar no admin
6. Usar rota padrão `/modulos/nome-do-modulo`

## Estrutura sugerida
```bash
app/modules/nome_do_modulo/
├── routes.py
├── models.py
├── services.py
└── templates/
```
