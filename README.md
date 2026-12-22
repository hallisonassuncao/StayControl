# STAYCONTROL — Smart Hotel Management Platform

Sistema Full Stack de gestão hoteleira desenvolvido com Django.

## Funcionalidades
- Dashboard com ocupação, quartos, hóspedes e receita recebida.
- CRUD de hóspedes, quartos, categorias, reservas, serviços e pagamentos.
- Mapa visual de quartos.
- Validação de datas e prevenção de conflito de reservas para o mesmo quarto.
- Autenticação, criação de usuário e logout seguro via POST.
- Auditoria básica de cadastros, edições e exclusões.
- API schema e documentação Swagger/ReDoc.
- Interface responsiva com identidade visual premium.

## Tecnologias
Python, Django, SQLite (desenvolvimento), Django REST Framework, drf-spectacular, HTML, CSS, JavaScript e Lucide.

## Instalação — Windows PowerShell
```powershell
cd STAYCONTROL
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations hotel
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Acesse http://127.0.0.1:8000/

## Documentação
- Swagger: http://127.0.0.1:8000/api/docs/
- ReDoc: http://127.0.0.1:8000/api/redoc/
- Admin: http://127.0.0.1:8000/admin/

## Rede local
Execute `python manage.py runserver 0.0.0.0:8000`, libere a porta no firewall se necessário e acesse pelo IPv4 do computador anfitrião. Para produção, use PostgreSQL, servidor WSGI/ASGI, HTTPS, `DEBUG=False`, hosts explícitos e gestão segura de segredos.

## Observações
O projeto é uma base funcional de portfólio. O endpoint de schema/documentação está configurado; os endpoints REST de negócio, integração de pagamento, envio de mensagens, leitura de QR Code e permissões por cargo são etapas de evolução. Não use dados reais de hóspedes sem implementar controles de privacidade, segurança e backup.
