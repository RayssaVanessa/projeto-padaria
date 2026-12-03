# Padaria Pão Quente - Site em Django

Site desenvolvido para a padaria da diretora Maria, com o objetivo de reduzir as filas e evitar que o cliente
precise ir até a padaria para comprar. Pelo site o cliente vê o cardápio, faz o pedido e escolhe se vai
retirar no balcão (sem fila) ou receber em casa. A padaria acompanha os pedidos pelo painel administrativo do Django.

## Como executar

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata produtos
python manage.py createsuperuser
python manage.py runserver
```

Acesse http://127.0.0.1:8000 (site) e http://127.0.0.1:8000/admin (painel da padaria).

## Tutorial de criação do projeto

### 1. Ambiente e instalação do Django

Foi criado um ambiente virtual para isolar as dependências e instalado o Django:

```bash
python3 -m venv venv
source venv/bin/activate
pip install django
```

> Print: terminal com a instalação do Django.

### 2. Criação do projeto e do app

```bash
django-admin startproject padaria .
python manage.py startapp loja
```

O projeto `padaria` guarda as configurações gerais e o app `loja` contém o site.
Em `padaria/settings.py` o app `loja` foi adicionado em `INSTALLED_APPS` e o idioma foi alterado para `pt-br`
com fuso horário `America/Sao_Paulo`.

> Print: estrutura de pastas do projeto.

### 3. Models (camada de dados)

Em `loja/models.py` foram criados dois modelos:

- **Produto**: nome, descrição, preço e se está disponível.
- **Pedido**: nome e telefone do cliente, produto, quantidade, tipo (retirada ou entrega) e endereço.
  O método `total()` calcula o valor do pedido.

Depois as tabelas foram criadas no banco SQLite:

```bash
python manage.py makemigrations
python manage.py migrate
```

> Print: código do `models.py` e saída do `migrate`.

### 4. Painel administrativo

Os modelos foram registrados em `loja/admin.py`. Assim a padaria pode cadastrar produtos, alterar preços
e ver os pedidos recebidos sem precisar de programação.

```bash
python manage.py createsuperuser
```

> Print: tela de pedidos no `/admin`.

### 5. Formulário de pedido

Em `loja/forms.py` foi criado o `PedidoForm`, baseado no modelo `Pedido`. Ele mostra apenas produtos
disponíveis e exige o endereço quando o cliente escolhe entrega.

### 6. Views e URLs

Em `loja/views.py` foram criadas as páginas:

| URL | View | Descrição |
|-----|------|-----------|
| `/` | `inicio` | Página inicial com destaques |
| `/cardapio/` | `cardapio` | Lista de produtos |
| `/pedido/` | `fazer_pedido` | Formulário de pedido |
| `/pedido/<id>/` | `pedido_confirmado` | Confirmação com o total |
| `/contato/` | `contato` | Endereço e horários |

As rotas estão em `loja/urls.py` e foram incluídas em `padaria/urls.py`.

### 7. Templates e estilo

Os templates ficam em `loja/templates/loja/`. O `base.html` tem o cabeçalho, o menu e o rodapé,
e as outras páginas herdam dele com `{% extends %}`. O CSS está em `loja/static/loja/estilo.css`.

> Prints: página inicial, cardápio, formulário de pedido e confirmação.

### 8. Dados iniciais

O arquivo `loja/fixtures/produtos.json` contém produtos de exemplo, carregados com:

```bash
python manage.py loaddata produtos
```

### 9. Hospedagem no GitHub

```bash
git init
git add .
git commit -m "Site da padaria em Django"
git remote add origin https://github.com/SEU_USUARIO/projeto-padaria.git
git push -u origin main
```

## Como o site resolve os problemas da padaria

- **Filas longas**: o cliente faz o pedido antes e retira no balcão de pedidos online.
- **Deslocamento até a padaria**: opção de entrega em casa.
- **Controle da padaria**: Maria acompanha todos os pedidos e produtos pelo painel administrativo.
