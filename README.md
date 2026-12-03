# Padaria Pão Quente - Site em Django

**Repositório:** https://github.com/RayssaVanessa/projeto-padaria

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
<img width="900" height="163" alt="Screenshot from 2026-12-03 00-29-24" src="https://github.com/user-attachments/assets/15e059f8-657b-43e5-940d-36b6647031de" />

*Figura 1 - Ativação do ambiente virtual e instalação do Django*

### 2. Criação do projeto e do app

```bash
django-admin startproject padaria .
python manage.py startapp loja
```

O projeto `padaria` guarda as configurações gerais e o app `loja` contém o site.
Em `padaria/settings.py` o app `loja` foi adicionado em `INSTALLED_APPS` e o idioma foi alterado para `pt-br`
com fuso horário `America/Sao_Paulo`.

<img width="283" height="676" alt="Screenshot from 2026-12-03 00-58-00" src="https://github.com/user-attachments/assets/86a6d578-0c9d-49c4-a7a4-bd7e7d2ffd2b" />

*Figura 2 - Estrutura de pastas do projeto `padaria` e do app `loja`*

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
<img width="828" height="640" alt="Screenshot from 2026-12-03 00-37-40" src="https://github.com/user-attachments/assets/adc81e76-17ab-4df4-9123-652fdbc9d6cf" />

*Figura 3 - Código do `models.py` com os modelos Produto e Pedido*

<img width="848" height="481" alt="Screenshot from 2026-12-03 00-36-37" src="https://github.com/user-attachments/assets/578b73c4-1dd6-4674-b959-9bf2b1b2bee5" />

*Figura 4 - Saída do comando `migrate` criando as tabelas no banco de dados*

### 4. Painel administrativo

Os modelos foram registrados em `loja/admin.py`. Assim a padaria pode cadastrar produtos, alterar preços
e ver os pedidos recebidos sem precisar de programação.

```bash
python manage.py createsuperuser
```
<img width="1919" height="607" alt="Screenshot from 2026-12-03 00-45-38" src="https://github.com/user-attachments/assets/051f62e9-33c2-458f-9eb1-8887a3aa5006" />

*Figura 5 - Painel administrativo com a lista de pedidos recebidos pelo site*

<img width="1919" height="590" alt="Screenshot from 2026-12-03 00-56-30" src="https://github.com/user-attachments/assets/3dc61f13-40bb-45fb-94fc-5a155b5c8da8" />

*Figura 6 - Painel administrativo com a lista de produtos, preços e disponibilidade*

### 5. Formulário de pedido

Em `loja/forms.py` foi criado o `PedidoForm`, baseado no modelo `Pedido`. Ele mostra apenas produtos
disponíveis e exige o endereço quando o cliente escolhe entrega.

<img width="1919" height="992" alt="Screenshot from 2026-12-03 01-02-30" src="https://github.com/user-attachments/assets/671072a6-2337-4e9d-9eaa-ecea20f71700" />

*Figura 7 - Validação do formulário exigindo o endereço quando o cliente escolhe entrega*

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

<img width="1595" height="328" alt="Screenshot from 2026-12-03 01-04-09" src="https://github.com/user-attachments/assets/5fe9add6-f5f0-43e4-9351-3a8b5dc4a720" />

*Figura 8 - Rotas do site definidas no `urls.py`*

<img width="1590" height="690" alt="Screenshot from 2026-12-03 01-03-24" src="https://github.com/user-attachments/assets/9862d0b6-31a0-491f-86ca-d2c07cba7df1" />

*Figura 9 - Views que montam cada página no `views.py`*

### 7. Templates e estilo

Os templates ficam em `loja/templates/loja/`. O `base.html` tem o cabeçalho, o menu e o rodapé,
e as outras páginas herdam dele com `{% extends %}`. O CSS está em `loja/static/loja/estilo.css`.

<img width="1919" height="809" alt="Screenshot from 2026-12-03 00-56-55" src="https://github.com/user-attachments/assets/ec6edd32-a6cb-46ea-a69d-ff8f9f01d3fe" />

*Figura 10 - Página inicial com o banner e os destaques do dia*

<img width="1918" height="1035" alt="Screenshot from 2026-12-03 00-44-28" src="https://github.com/user-attachments/assets/2c04dbe6-e2f5-4689-9fe9-8ab7178c079a" />

*Figura 11 - Página do cardápio com os produtos e o botão de pedir*

<img width="1919" height="988" alt="Screenshot from 2026-12-03 00-45-13" src="https://github.com/user-attachments/assets/a985397e-0bc0-495b-bf93-cdd4556c75e4" />

*Figura 12 - Formulário de pedido preenchido pelo cliente*

<img width="1919" height="996" alt="Screenshot from 2026-12-03 00-45-25" src="https://github.com/user-attachments/assets/c4039aa7-d1ea-422d-9586-5bbb20d377b1" />

*Figura 13 - Confirmação do pedido com o valor total e a forma de retirada*

### 8. Dados iniciais

O arquivo `loja/fixtures/produtos.json` contém produtos de exemplo, carregados com:

```bash
python manage.py loaddata produtos
```
<img width="1375" height="210" alt="Screenshot from 2026-12-03 00-59-36" src="https://github.com/user-attachments/assets/cc2e3ebc-b697-49a3-81f3-046f48c5239d" />

*Figura 14 - Carga dos 6 produtos de exemplo com o comando `loaddata`*

## Como o site resolve os problemas da padaria

- **Filas longas**: o cliente faz o pedido antes e retira no balcão de pedidos online.
- **Deslocamento até a padaria**: opção de entrega em casa.
- **Controle da padaria**: Maria acompanha todos os pedidos e produtos pelo painel administrativo.
