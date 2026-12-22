<h1 align="center">🏨 STAYCONTROL</h1>
<h3 align="center">Sistema Interno de Gestão Hoteleira</h3>
<p align="center"><strong>Hospitality Management System</strong></p>
<p align="center">Gestão de reservas, hóspedes, acomodações, serviços e operações hoteleiras em uma única plataforma.</p>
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

A plataforma centraliza o gerenciamento de reservas, hóspedes, acomodações, categorias, serviços e pagamentos em uma interface organizada e responsiva. Seu objetivo é facilitar o acompanhamento da operação diária e a consulta das informações do hotel.

> **Público-alvo:** equipe interna e gestores do hotel. O STAYCONTROL não é apresentado como um portal público de reservas para hóspedes. O acesso exclusivo a funcionários depende da configuração de autenticação, autorização e cadastro de usuários no sistema.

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
|---|---|
| Python | Linguagem principal |
| Django | Framework backend |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização e responsividade |
| JavaScript | Interatividade |
| Lucide | Ícones |
| SQLite | Banco de dados |

## 🏗️ Arquitetura

O projeto utiliza a arquitetura **MVT (Model-View-Template)** do Django:

- **Models:** estruturas de dados.
- **Views:** requisições e regras de negócio.
- **Templates:** apresentação das páginas.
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
└── README.md
```

> Estrutura ilustrativa baseada na organização apresentada. Alguns arquivos e diretórios podem variar.

---

## ⚙️ Instalação e execução

### 1. Clone o repositório

```powershell
git clone https://github.com/hallisonassuncao/StayControl.git
```

### 2. Acesse a pasta do projeto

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

As capturas abaixo apresentam telas reais da interface do STAYCONTROL. Os registros e indicadores exibidos correspondem ao ambiente demonstrado nas imagens.

### 🔐 Tela de acesso

==> Interface de autenticação com identidade visual em azul-marinho e dourado, campos de usuário e senha e acesso ao cadastro de novas contas. O painel institucional destaca a proposta de gestão inteligente e hospitalidade.

![Tela de login do STAYCONTROL com painel institucional e formulário de acesso](docs/images/login.png)

### 📊 Dashboard

==> Painel inicial com visão resumida da operação: total de quartos, unidades disponíveis, hóspedes cadastrados, receita recebida, taxa de ocupação e movimentações previstas. Os números da captura são ilustrativos do estado do sistema naquele momento.

![Dashboard do STAYCONTROL com indicadores operacionais e ocupação](docs/images/dashboard.png)

### 📅 Reservas

==> Listagem de reservas com campo de busca, identificação do hóspede, quarto vinculado, período de hospedagem e ações para editar ou excluir registros. A captura apresenta uma reserva de Leticia Camila no quarto 101.

![Tela de reservas do STAYCONTROL com listagem e ações de gerenciamento](docs/images/reservas.png)

### 🛏️ Mapa de quartos

==> Visualização das acomodações em cartões, com número, categoria, andar, capacidade e situação do quarto. A imagem mostra o quarto 101, categoria Standard, marcado como disponível.

![Mapa de quartos do STAYCONTROL mostrando o quarto 101 disponível](docs/images/mapa-quartos.png)

### 💳 Pagamentos

==> Tela de consulta e gerenciamento dos pagamentos, com busca, detalhes do registro, situação do pagamento e ações de edição ou exclusão. A captura mostra um registro associado a Leticia Camila, no valor de R$ 1.080,00, marcado como pago.

![Tela de pagamentos do STAYCONTROL com registro e status pago](docs/images/pagamentos.png)

> Para que as imagens apareçam no GitHub, mantenha a pasta `docs/images/` junto do `README.md` no repositório.

---

## 🎯 Objetivos do projeto

- Aplicar conhecimentos de desenvolvimento Full Stack com Python e Django.
- Implementar gerenciamento de dados, autenticação e controle de acesso.
- Integrar frontend e backend em uma solução organizada.
- Desenvolver interfaces administrativas com foco em usabilidade.

## 🚀 Possíveis evoluções

- Relatórios gerenciais e indicadores de desempenho.
- Integração com gateways de pagamento.
- Controle financeiro avançado.
- Notificações automáticas de reservas.
- Gestão de check-in e check-out.
- Relatórios de ocupação e disponibilidade.
- API REST para integração com outros sistemas.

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
