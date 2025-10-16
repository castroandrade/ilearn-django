# System iLearn

Este repositório contém o código fonte do sistema "iLearn", desenvolvido em Django e Python. O sistema é uma plataforma de cursos online completa e intuitiva. Com o iLearn, você pode comprar e gerenciar seus cursos, verificar seu desempenho, ver vídeo-aulas, ler resumos, ouvir podcasts, responder a perguntas e conversar nos fóruns disponíveis, além de imergir em temas do mundo inteiro com cursos de vários idiomas diferentes.

### Tecnologias Utilizadas

- Python: Linguagem de programação amplamente usada em aplicações da Web, desenvolvimento de software, ciência de dados e machine learning (ML).
- Django: Framework de web server-side extremamente popular e repleto de características, escrito em Python.
- Django Environ: Gerenciamento de variáveis de ambiente e segredos via arquivo `.env`.
- Mercado Pago SDK: Integração de pagamentos (checkout, preferências e retorno automático).
- Psycopg2: Driver PostgreSQL para Django.
- Django Humanize: Filtros de formatação amigáveis em templates (datas, números, etc.).
- Faker: Geração de dados fictícios (útil para seeds e testes).
- HTML (Linguagem de Marcação de HiperTexto): É o bloco de construção mais básico da web.
- CSS (Cascading Style Sheets ou Folhas de Estilo em Cascata): É uma linguagem de estilo usada para descrever a apresentação de um documento escrito em HTML ou em XML.

### Funcionalidades Principais

- Autenticação e perfil de usuário personalizados.
- Catálogo de cursos com detalhes, prévia e organização por categorias.
- Carrinho de compras e checkout integrado ao Mercado Pago (retorno automático).
- Consumo de conteúdos do curso: vídeo-aulas, resumos em texto e podcasts.
- Perguntas e fórum por curso para interação entre alunos.
- Acompanhamento de progresso e histórico de compras.
- Área do aluno com cursos adquiridos e acesso imediato.
- E-mails transacionais via SMTP (Gmail) para eventos importantes.
- Painel administrativo do Django para gestão de usuários e cursos.

#### Imagens

##### Tela de Login
![Tela de Login](iLearn/usuarios/static/assets/login.png)

##### Catálogo de Cursos
![Catálogo de Cursos](iLearn/usuarios/static/assets/catalogo.png)

##### Carrinho e Pagamento
![Carrinho e Pagamento](iLearn/usuarios/static/assets/checkout.png)


### Pré-requisitos

- Python (versão recomendada: 3.11).
- Django (versão recomendada: 5.1).
- Banco de dados: PostgreSQL é recomendado, mas outros podem ser utilizados.

### Instalação

Clone o repositório:

```
https://github.com/castroandrade/ilearn-django.git
```

Crie um ambiente virtual (recomendado):

```
python -m venv venv
```

```
source venv/bin/activate  # Para Linux/macOS
```

```
venv\Scripts\activate  # Para Windows
```

Instale as dependências:

```
pip install -r requirements.txt
```

```
cd iLearn
```

Configure o banco de dados:

- Crie um banco de dados: Siga as instruções do seu banco de dados para criar um novo banco.
- Configure o Django e o seu banco: Crie um arquivo .env em iLearn/iLearn/ (mesma pasta que contém o settings.py) e configure as informações de conexão do seu banco de dados.

.env:

```
SECRET_KEY=your_secret_key # Em iLearn/iLearn/settings.py há uma SECRET_KEY gerada pelo Django
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
ENV_EMAIL_HOST_USER=your_mail_google
ENV_EMAIL_HOST_PASSWORD=your_password_google # Não é a senha pessoal, gere uma senha de App Google
MERCADO_PAGO_ACCESS_TOKEN=your_mercadopago_access_token
```

Faça as migrações:

```
python manage.py makemigrations
```

```
python manage.py migrate
```

Crie um superusuário:

```
python manage.py createsuperuser
```

### Execução

Inicie o servidor de desenvolvimento:

```
python manage.py runserver
```

Acesse http://127.0.0.1:8000/ no seu navegador.

### Estrutura do Projeto

- iLearn: Diretório principal do projeto contendo as aplicações do Django.
- cursos: Aplicação responsável pelos cursos.
- iLearn: Diretório para configurações da aplicação (settings, urls...).
- usuarios: Aplicação responsável pelos usuários.
- manage.py: Script de gerenciamento do Django.
- requirements.txt: Lista das dependências do projeto.
- static: Diretório para arquivos estáticos (CSS, JavaScript, imagens).
- templates: Diretório para templates HTML.

# Use o código com cuidado!
