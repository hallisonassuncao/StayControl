# 🏨 STAYCONTROL
### Plataforma Inteligente de Gestão Hoteleira

<p align="center">
  <strong>Hospitality Management System</strong>
</p>

<p align="center">
  Gestão de reservas, hóspedes, acomodações, serviços e operações hoteleiras em uma única plataforma.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
</p>

---

## 📌 Sobre o projeto

O **STAYCONTROL** é uma aplicação web desenvolvida para centralizar e simplificar o gerenciamento de operações hoteleiras.

A plataforma oferece uma interface moderna e intuitiva para organizar informações relacionadas a reservas, hóspedes, quartos, categorias, serviços e pagamentos.

O sistema foi concebido para proporcionar maior controle operacional, organização das informações e praticidade na administração de estabelecimentos do setor de hospitalidade.

## ✨ Funcionalidades

### 📊 Dashboard
- Painel centralizado de acompanhamento operacional.
- Visualização das informações principais do sistema.
- Interface organizada para facilitar a gestão diária.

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
- Organização visual com foco em usabilidade.

## 🖥️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Django | Framework backend |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização e responsividade |
| JavaScript | Interatividade da interface |
| Lucide | Biblioteca de ícones |
| SQLite | Banco de dados padrão de desenvolvimento Django |

## 📂 Estrutura do projeto

```text
STAYCONTROL/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── hotel/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
└── README.md
```

*Estrutura ilustrativa: adapte os nomes das pastas e aplicativos à organização real do repositório.*

## ⚙️ Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/hallisonassuncao/STAYCONTROL.git
```

### 2. Acesse a pasta

```bash
cd STAYCONTROL
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute as migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Crie um usuário administrador

```bash
python manage.py createsuperuser
```

### 8. Inicie o servidor

```bash
python manage.py runserver
```

Acesse a aplicação:

- **Sistema:** http://127.0.0.1:8000/
- **Administração:** http://127.0.0.1:8000/admin/

## 📸 Demonstração do sistema

Adicione capturas de tela reais da aplicação para apresentar seus principais recursos.

Sugestão de organização:

| Tela | Descrição |
|---|---|
| Dashboard | Visão geral da operação hoteleira |
| Reservas | Gerenciamento de hospedagens |
| Mapa de quartos | Visualização das acomodações |
| Hóspedes | Cadastro e consulta de hóspedes |
| Gestão | Categorias, serviços e pagamentos |
| Menu do usuário | Administração e encerramento de sessão |

## 🎯 Objetivos do projeto

- Aplicar conhecimentos de desenvolvimento Full Stack.
- Desenvolver uma aplicação web utilizando Django.
- Implementar operações de gerenciamento de dados.
- Trabalhar com autenticação e controle de acesso.
- Desenvolver interfaces administrativas modernas.
- Integrar frontend e backend em uma solução organizada.

## 🚀 Possíveis evoluções

- Relatórios gerenciais e indicadores de desempenho.
- Integração com gateways de pagamento.
- Controle financeiro avançado.
- Notificações automáticas de reservas.
- Gestão de check-in e check-out.
- Relatórios de ocupação e disponibilidade.
- API REST para integração com outros sistemas.

## 👨‍💻 Autor

**Hallison Assunção**

Desenvolvedor Full Stack | Python | Django | JavaScript

- GitHub: [@hallisonassuncao](https://github.com/hallisonassuncao)

## 📄 Licença

Este projeto foi desenvolvido para fins acadêmicos e de portfólio profissional.

---

<p align="center">
  <strong>STAYCONTROL</strong>
  <br>
  Hospitality, managed beautifully.
  <br><br>
  Desenvolvido por Hallison Assunção Costa.
</p>