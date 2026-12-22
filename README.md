<h1 align="center">🏨 STAYCONTROL</h1>
<h3 align="center">Plataforma Inteligente de Gestão Hoteleira</h3>

<p align="center"><strong>Hospitality Management System</strong></p>
<p align="center">Gestão inteligente de reservas, hóspedes, acomodações, serviços e operações hoteleiras em uma única plataforma.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&amp;logo=django&amp;logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&amp;logo=html5&amp;logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&amp;logo=css3&amp;logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&amp;logo=javascript&amp;logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&amp;logo=sqlite&amp;logoColor=white" alt="SQLite">
</p>

---

## 📌 Sobre o projeto

O **STAYCONTROL** é uma aplicação web Full Stack desenvolvida para centralizar, organizar e simplificar a administração de estabelecimentos hoteleiros.

A plataforma reúne funcionalidades administrativas e operacionais em um ambiente moderno, intuitivo e responsivo, permitindo o gerenciamento de reservas, hóspedes, acomodações, categorias, serviços e pagamentos.

Desenvolvido com Python e Django, o sistema busca proporcionar maior organização dos processos, centralização das informações e eficiência na gestão hoteleira.

## ✨ Funcionalidades

### 📊 Dashboard

- Painel centralizado de acompanhamento operacional.
- Visualização das principais informações do sistema.
- Organização dos dados para facilitar a gestão diária.

### 📅 Gestão de reservas

- Cadastro e gerenciamento de reservas.
- Organização das informações de hospedagem.
- Acompanhamento das operações de reservas.

### 🛏️ Gestão de quartos

- Cadastro e administração de acomodações.
- Organização dos quartos por categorias.
- Mapa visual de quartos para acompanhamento operacional.

### 👥 Gestão de hóspedes

- Cadastro e gerenciamento de hóspedes.
- Centralização das informações cadastrais.
- Consulta e organização dos registros.

### 🧩 Gestão administrativa

- Gerenciamento de categorias.
- Cadastro e organização de serviços.
- Controle e acompanhamento de pagamentos.

### 🔐 Segurança e autenticação

- Autenticação de usuários.
- Controle de acesso às áreas administrativas.
- Encerramento seguro da sessão.
- Proteção de formulários com CSRF.

### 🎨 Interface e experiência do usuário

- Layout administrativo moderno.
- Menu lateral de navegação.
- Menu suspenso de usuário.
- Design responsivo.
- Ícones utilizando Lucide.
- Interface desenvolvida com foco em usabilidade e organização visual.

---

## 🖥️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|------------|-----------|
| Python | Linguagem principal |
| Django | Framework backend |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização e responsividade |
| JavaScript | Interatividade da interface |
| Lucide | Biblioteca de ícones |
| SQLite | Banco de dados |

---

## 🏗️ Arquitetura

O STAYCONTROL utiliza a arquitetura **MVT (Model-View-Template)** do Django, organizando a aplicação em camadas responsáveis pelo gerenciamento dos dados, processamento das requisições e apresentação das interfaces.

- **Models:** definição e gerenciamento dos dados.
- **Views:** processamento das requisições e regras de negócio.
- **Templates:** apresentação das interfaces.
- **Static:** arquivos CSS, JavaScript e recursos visuais.
- **Migrations:** gerenciamento da evolução do banco de dados.

Essa organização facilita a manutenção, evolução e escalabilidade do projeto.

---

## 📂 Estrutura do projeto

```text
STAYCONTROL/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── hotel/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
└── README.md
```

> Estrutura ilustrativa. Ajuste os diretórios e arquivos conforme a organização real do repositório.

---

## ⚙️ Instalação e execução

### 1. Clone o repositório

```powershell
git clone https://github.com/hallisonassuncao/STAYCONTROL.git
```

### 2. Acesse a pasta do projeto

```powershell
cd STAYCONTROL
```

### 3. Crie o ambiente virtual

```powershell
python -m venv .venv
```

### 4. Ative o ambiente virtual (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instale as dependências

```powershell
pip install -r requirements.txt
```

### 6. Execute as migrações

```powershell
python manage.py migrate
```

Caso existam alterações nos modelos ainda não migradas:

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 7. Crie um usuário administrador

```powershell
python manage.py createsuperuser
```

### 8. Inicie o servidor

```powershell
python manage.py runserver
```

---

## 🌐 Acesso à aplicação

Após iniciar o servidor, acesse:

| Ambiente | Endereço |
|----------|----------|
| Sistema STAYCONTROL | [http://127.0.0.1:8000/](http://127.0.0.1:8000/) |
| Administração Django | [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) |

---

## 📸 Demonstração do sistema

O STAYCONTROL possui uma interface administrativa desenvolvida para facilitar a navegação e o gerenciamento das operações hoteleiras.

Adicione capturas de tela reais para apresentar as principais funcionalidades da plataforma.

| Tela | Descrição |
|------|-----------|
| Dashboard | Visão geral da operação hoteleira |
| Reservas | Gerenciamento de hospedagens |
| Mapa de quartos | Visualização das acomodações |
| Hóspedes | Cadastro e consulta de hóspedes |
| Gestão administrativa | Categorias, serviços e pagamentos |
| Menu do usuário | Perfil e encerramento de sessão |

---

## 🎯 Objetivos do projeto

- Aplicar conhecimentos de desenvolvimento Full Stack.
- Desenvolver uma aplicação web utilizando Python e Django.
- Implementar operações de gerenciamento de dados.
- Trabalhar com autenticação e controle de acesso.
- Desenvolver interfaces administrativas modernas.
- Integrar frontend e backend em uma solução organizada.
- Aplicar boas práticas de desenvolvimento de software.

---

## 🚀 Possíveis evoluções

- Relatórios gerenciais e indicadores de desempenho.
- Integração com gateways de pagamento.
- Controle financeiro avançado.
- Notificações automáticas de reservas.
- Gestão de check-in e check-out.
- Relatórios de ocupação e disponibilidade.
- API REST para integração com outros sistemas.

---

## 🤖 Desenvolvedor

<p align="center"><strong>Hallison Assunção</strong></p>
<p align="center"><strong>Desenvolvimento Full Stack | Tecnologia da Informação</strong></p>
<p align="center">
  <a href="https://github.com/hallisonassuncao">
    <img src="https://img.shields.io/badge/GITHUB-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub">
  </a>
</p>

<br>

---

<h2 align="center">🏨 STAYCONTROL</h2>
<p align="center"><strong>Sua gestão hoteleira sob controle.</strong></p>
<p align="center"><em>Hospitality, managed beautifully.</em></p>

<br>

<p align="center">Copyright © 2026 Hallison Assunção.</p>
<p align="center">Desenvolvido por Hallison Assunção.</p>
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&amp;color=0:087F98,45:1646A8,100:101A3B&amp;height=75&amp;section=footer" width="100%" alt="Rodapé azul STAYCONTROL">
</p>
