# MaterCheck API

## Descrição

API do MaterCheck, uma aplicação web acadêmica para apoiar a organização da jornada da maternidade por meio de checklists, execuções, respostas, métricas e mensagens de apoio.

O objetivo do projeto é organizar informações e pendências relacionadas a pré-natal, preparação para o parto, pós-parto e primeiros cuidados, sem substituir orientação médica, psicológica ou profissional.

## Tecnologias

- Python
- Flask
- Flask-RESTX
- Flask-CORS
- SQLAlchemy
- SQLite

## Como Rodar

Execute os comandos dentro da pasta `backend`.

### 1. Criar Ambiente Virtual

```bash
python -m venv venv
```

### 2. Ativar Ambiente Virtual

No Linux:

```bash
source venv/bin/activate
```

No Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Criar e Popular o Banco

```bash
python dados_iniciais.py
```

Esse comando cria as tabelas no SQLite e cadastra os checklists oficiais, itens modelo e mensagens de apoio.

### 5. Rodar a API

```bash
python app.py
```

### 6. Acessar o Swagger

Abra no navegador:

```text
http://127.0.0.1:5000/docs
```

## Rotas Principais

- `GET /`
- `GET /api/usuarios`
- `POST /api/usuarios`
- `DELETE /api/usuarios/<id>`
- `GET /api/checklists`
- `POST /api/checklists`
- `DELETE /api/checklists/<id>`
- `GET /api/checklists/<id>/itens`
- `GET /api/execucoes`
- `POST /api/execucoes`
- `POST /api/execucoes/<id>/respostas`
- `GET /api/execucoes/<id>/metricas`
- `GET /api/mensagens/apoio`

## Dados Iniciais

O arquivo `dados_iniciais.py` cadastra:

- checklists oficiais do MaterCheck;
- itens modelo dos checklists;
- mensagens de apoio.

Checklists oficiais possuem:

```text
origem = sistema
usuario_id = NULL
```

Esses checklists não podem ser excluídos pela API.

## Aviso Sobre Usuários

O cadastro de usuário é simplificado.

Este MVP não possui:

- login;
- senha;
- autenticação;
- sessão;
- token;
- controle real de acesso.

O usuário existe apenas para demonstrar vínculo entre dados no banco.

Em uma versão real, seria necessário implementar autenticação, controle de acesso e tratamento adequado de dados sensíveis.

## Aviso Ético e de Segurança

Este é um MVP acadêmico.

O MaterCheck oferece apoio organizacional e mensagens de acolhimento leve. Ele não realiza diagnóstico, não promete resultados e não substitui orientação médica, psicológica ou profissional.

O MVP deve usar dados fictícios ou demonstrativos e não deve ser usado em produção para armazenar dados reais de saúde.
