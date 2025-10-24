# 🎓 Seminário Django

<img width="585" height="153" alt="logo" src="https://github.com/user-attachments/assets/f7722d37-0154-43a8-b31c-59d6edfec7ac" />

## Sobre o Projeto

Este projeto foi desenvolvido para um **seminário sobre o framework Django**, demonstrando de forma prática:

* Estrutura básica de um projeto Django
* Organização do código **MTV (Model-Template-View)**
* Criação de páginas web dinâmicas
* Exibição de imagens e navegação entre páginas
* Interface administrativa automática

## Objetivo

O objetivo do seminário é apresentar:

1. Conceitos fundamentais do Django
2. Estrutura de pastas e organização do código
3. Criação de views, templates e rotas
4. Funcionalidades básicas de uma aplicação web

## Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=flat\&logo=python\&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat\&logo=django\&logoColor=white)

* HTML5
* CSS3

## Como Executar

```bash
# 1️⃣ Clone o repositório
git clone https://github.com/Rejane-prog/Seminario-Framework-Django.git

# 2️⃣ Entre na pasta correta (onde está o manage.py)
cd "C:\Users\aluno.EMBARQUEDIGITAL\Downloads\Seminario-Framework-Django-main\Seminario-Framework-Django-main"

# 3️⃣ Crie o ambiente virtual
python -m venv venv

# 4️⃣ Ative o ambiente virtual
# Caso dê erro, permita execução de scripts:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
venv\Scripts\activate

# 5️⃣ Instale as dependências
# Se houver requirements.txt:
pip install -r requirements.txt
# Se não houver, instale manualmente:
pip install django python-dotenv

# 6️⃣ Execute as migrações do banco de dados
python manage.py migrate

# 7️⃣ (Opcional) Crie um superusuário para acessar o admin
python manage.py createsuperuser

# 8️⃣ Rode o servidor Django
python manage.py runserver

# 9️⃣ Abra no navegador
# Site principal: http://127.0.0.1:8000/
# Painel admin: http://127.0.0.1:8000/admin/

```

## Estrutura do Projeto

```
Framework-Django/
├── setup/         # Configurações do Django
├── galeria/       # Aplicativo principal
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
├── static/        # CSS e imagens
├── manage.py
└── requirements.txt
```

## Funcionalidades

* Galeria de slides
* Páginas dinâmicas com templates
* Interface administrativa pronta do Django
* Organização de pastas seguindo o padrão MTV

## Conclusão

O projeto demonstra de forma prática os **conceitos do Django**, permitindo entender desde a criação de rotas até a exibição de conteúdo e administração de dados. Serve como base para projetos mais complexos.

## 👩‍💻 Autor

**Rejane Mendonça**
[GitHub](https://github.com/Rejane-prog)
