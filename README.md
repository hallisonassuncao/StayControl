<h1 align="center">🏨 STAYCONTROL</h1>
<h3 align="center">Sistema Interno de Gestão Hoteleira</h3>
<p align="center">Gestão inteligente de reservas, hóspedes, acomodações, serviços e operações hoteleiras.</p>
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

O **STAYCONTROL** é uma aplicação web Full Stack desenvolvida com Python e Django para **uso interno de estabelecimentos hoteleiros**, voltada às atividades administrativas e operacionais de funcionários e gestores.

A plataforma centraliza reservas, hóspedes, acomodações, categorias, serviços e pagamentos em uma interface organizada e responsiva. Seu objetivo é facilitar o acompanhamento da operação diária e a consulta das informações do hotel.

> **Público-alvo:** equipe interna e gestores do hotel. Não é um portal público de reservas. A exclusividade de acesso depende da configuração de autenticação, autorização e cadastro de usuários no sistema.

## ✨ Funcionalidades

### 📊 Dashboard
- Painel centralizado de acompanhamento operacional.
- Indicadores de quartos, hóspedes, receita e ocupação.
- Movimentação diária e próximas reservas.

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
- Encerramento de sessão.
- Proteção de formulários com CSRF.

### 🎨 Interface e experiência do usuário
- Layout administrativo moderno.
- Menu lateral de navegação e menu suspenso de usuário.
- Design responsivo e ícones Lucide.

---

## 🖥️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Django | Framework backend |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização e responsividade |
| JavaScript | Interatividade |
| Lucide | Biblioteca de ícones |
| SQLite | Banco de dados |

## 🏗️ Arquitetura

O projeto utiliza a arquitetura **MVT (Model-View-Template)** do Django:

- **Models:** definição e gerenciamento dos dados.
- **Views:** processamento das requisições e regras de negócio.
- **Templates:** apresentação das interfaces.
- **Static:** CSS, JavaScript e recursos visuais.
- **Migrations:** evolução do banco de dados.

## 📂 Estrutura do projeto

```text
STAYCONTROL/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── staycontrol/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── hotel/
├── templates/
│   ├── base.html
│   └── hotel/
│       ├── dashboard.html
│       ├── form.html
│       ├── list.html
│       └── room_board.html
├── static/
│   └── css/
│       └── app.css
├── docs/images/
├── LICENSE
└── README.md
```

> Estrutura ilustrativa. Ajuste conforme os arquivos reais do repositório.

---

## ⚙️ Instalação e execução

### 1. Clone o repositório
```powershell
git clone https://github.com/hallisonassuncao/StayControl.git
```
### 2. Acesse a pasta
```powershell
cd StayControl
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

### 🌐 Acesso à aplicação

| Ambiente | Endereço |
|---|---|
| Sistema STAYCONTROL | [http://127.0.0.1:8000/](http://127.0.0.1:8000/) |
| Administração Django | [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) |

---

## 📸 Demonstração do sistema

Capturas reais da interface do STAYCONTROL. Os registros e indicadores refletem o ambiente demonstrado nas imagens.

### 🔐 Tela de acesso
==> Interface de autenticação com identidade visual azul-marinho e dourado, campos de usuário e senha e painel institucional.

![Tela de login do STAYCONTROL](docs/images/login.png)

### 📊 Dashboard
==> Visão resumida da operação: quartos, hóspedes, receita, ocupação e movimentações previstas.

![Dashboard do STAYCONTROL](docs/images/dashboard.png)

### 📅 Reservas
==> Listagem com busca, hóspede, quarto, período de hospedagem e ações de gerenciamento. A captura apresenta Leticia Camila no quarto 101.

![Reservas do STAYCONTROL](docs/images/reservas.png)

### 🛏️ Mapa de quartos
==> Cartões com número, categoria, andar, capacidade e situação. A imagem mostra o quarto 101, Standard, disponível.

![Mapa de quartos do STAYCONTROL](docs/images/mapa-quartos.png)

### 💳 Pagamentos
==> Consulta e gerenciamento de pagamentos com busca, detalhes e ações. A captura mostra um registro de R$ 1.080,00 associado a Leticia Camila, marcado como pago.

![Pagamentos do STAYCONTROL](docs/images/pagamentos.png)

> Para exibir as imagens no GitHub, mantenha a pasta `docs/images/` junto do `README.md`.

---

## 🎯 Objetivos do projeto

- Aplicar conhecimentos de desenvolvimento Full Stack.
- Desenvolver uma aplicação web utilizando Python e Django.
- Implementar operações de gerenciamento de dados.
- Trabalhar com autenticação e controle de acesso.
- Desenvolver interfaces administrativas modernas.
- Integrar frontend e backend em uma solução organizada.
- Aplicar boas práticas de desenvolvimento de software.

## 🚀 Possíveis evoluções

- Relatórios gerenciais e indicadores de desempenho.
- Integração com gateways de pagamento.
- Controle financeiro avançado.
- Notificações automáticas de reservas.
- Gestão de check-in e check-out.
- Relatórios de ocupação e disponibilidade.
- API REST para integração com outros sistemas.

---

## 📄 Licença

Este projeto está disponível sob a **Licença MIT**. Consulte o arquivo [LICENSE](LICENSE) para os termos de uso, modificação e distribuição.

> O STAYCONTROL foi projetado para uso interno na operação hoteleira, mas sua licença de código-fonte permite reutilização e distribuição conforme os termos MIT.

---

## 👨‍💻 Desenvolvedor

<h3 align="center">Hallison Assunção</h3>
<p align="center">Desenvolvedor Full Stack | Python | Django | JavaScript</p>
<p align="center"><a href="https://github.com/hallisonassuncao"><img src="https://img.shields.io/badge/GITHUB-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="GitHub"></a></p>

---

<h3 align="center">🏨 STAYCONTROL</h3>
<p align="center"><strong>Sua gestão hoteleira sob controle.</strong></p>
<p align="center"><small>Copyright © 2026 Hallison Assunção</small></p>
<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&amp;color=0:087F98,45:1646A8,100:101A3B&amp;height=115&amp;section=footer" width="100%" alt="Rodapé azul ondulado STAYCONTROL"></p>
