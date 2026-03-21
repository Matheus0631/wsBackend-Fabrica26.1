# 🚀 PokéDex Django - Fábrica de Software 26.1

Este projeto é uma aplicação Web desenvolvida com **Django** para o gerenciamento de times de Pokémon. Ele utiliza a **PokéAPI** para buscar dados reais e possui regras de negócio específicas, como o limite de membros por time.

## 📌 Requisitos Atendidos (Checklist)
- [x] **CRUD Completo:** Listagem, Criação, Edição e Exclusão.
- [x] **Consumo de API Externa:** Integração com a PokéAPI para validação e busca de imagens/tipos.
- [x] **Entidades Relacionadas:** Uso de `ForeignKey` conectando as tabelas `Time` e `Pokemon`.
- [x] **Regra de Negócio:** Trava de segurança que impede mais de 6 Pokémons no banco/time.
- [x] **Arquivos de Configuração:** `.gitignore`, `requirements.txt` e `Dockerfile` inclusos.
- [x] **Interface UI/UX:** Cards customizados com cores baseadas no tipo do Pokémon.

## 🛠️ Tecnologias Utilizadas
- **Python 3.13**
- **Django 5.x**
- **Requests** (para consumo da API)
- **SQLite** (banco de dados local)
- **Docker** (containerização)

## 🚀 Como Executar o Projeto

### 1. Instalação Manual
1. Clone o repositório:
   ```bash
   git clone [https://github.com/Matheus0631/wsBackend-Fabrica26.1.git](https://github.com/Matheus0631/wsBackend-Fabrica26.1.git)

   Crie um ambiente virtual e instale as dependências:

    Bash
    python -m venv venv
    # No Windows:
    .\venv\Scripts\activate
    pip install -r requirements.txt
    Prepare o banco de dados:

    Bash
    python manage.py makemigrations
    python manage.py migrate
    Crie um superusuário (opcional, para acessar o admin):

    Bash
    python manage.py createsuperuser
    Inicie o servidor:

    Bash
    python manage.py runserver
    2. Execução via Docker
    Para rodar o projeto em um container:

    Bash
    docker build -t pokedex-app .
    docker run -p 8000:8000 pokedex-app
    ⚙️ Configuração Importante
    Para que o sistema funcione corretamente, é necessário:

    Acessar o painel administrativo (/admin).

    Cadastrar ao menos um Time (ex: "Time Principal").

    No formulário de criação de Pokémon, selecionar o Time correspondente.