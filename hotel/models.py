from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import date

class Guest(models.Model):
    full_name = models.CharField("Nome completo", max_length=140)
    email = models.EmailField("E-mail", blank=True)
    phone = models.CharField("Telefone", max_length=25)
    document = models.CharField("CPF/Documento", max_length=30, blank=True)
    city = models.CharField("Cidade", max_length=90, blank=True)
    notes = models.TextField("Observações", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["full_name"]
    def __str__(self): return self.full_name

class RoomType(models.Model):
    name = models.CharField("Categoria", max_length=70, unique=True)
    description = models.TextField("Descrição", blank=True)
    capacity = models.PositiveSmallIntegerField("Capacidade", default=2)
    daily_rate = models.DecimalField("Diária base", max_digits=10, decimal_places=2)
    amenities = models.CharField("Comodidades", max_length=220, blank=True)
    def __str__(self): return self.name

class Room(models.Model):
    STATUS = [("available","Disponível"),("occupied","Ocupado"),("maintenance","Manutenção"),("cleaning","Limpeza")]
    number = models.CharField("Número", max_length=10, unique=True)
    room_type = models.ForeignKey(RoomType, on_delete=models.PROTECT, related_name="rooms", verbose_name="Categoria")
    floor = models.PositiveSmallIntegerField("Andar", default=1)
    status = models.CharField("Situação", max_length=20, choices=STATUS, default="available")
    notes = models.TextField("Observações", blank=True)
    class Meta: ordering = ["number"]
    def __str__(self): return f"Quarto {self.number}"

class Reservation(models.Model):
    STATUS = [("pending","Pendente"),("confirmed","Confirmada"),("checked_in","Hospedado"),("checked_out","Finalizada"),("cancelled","Cancelada")]
    guest = models.ForeignKey(Guest, on_delete=models.PROTECT, related_name="reservations", verbose_name="Hóspede")
    room = models.ForeignKey(Room, on_delete=models.PROTECT, related_name="reservations", verbose_name="Quarto")
    check_in = models.DateField("Entrada")
    check_out = models.DateField("Saída")
    guests_count = models.PositiveSmallIntegerField("Quantidade de hóspedes", default=1)
    status = models.CharField("Status", max_length=20, choices=STATUS, default="pending")
    total_amount = models.DecimalField("Valor total", max_digits=10, decimal_places=2, default=0)
    notes = models.TextField("Observações", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-check_in"]
    def __str__(self): return f"{self.guest} · {self.room} ({self.check_in:%d/%m/%Y})"
    @property
    def nights(self): return max((self.check_out - self.check_in).days, 0)

class HotelService(models.Model):
    name = models.CharField("Serviço", max_length=100)
    description = models.CharField("Descrição", max_length=220, blank=True)
    price = models.DecimalField("Preço", max_digits=9, decimal_places=2)
    active = models.BooleanField("Ativo", default=True)
    def __str__(self): return self.name

class ServiceUse(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name="service_uses", verbose_name="Reserva")
    service = models.ForeignKey(HotelService, on_delete=models.PROTECT, verbose_name="Serviço")
    quantity = models.PositiveSmallIntegerField("Quantidade", default=1)
    used_at = models.DateTimeField("Utilizado em", default=timezone.now)
    @property
    def subtotal(self): return self.service.price * self.quantity
    def __str__(self): return f"{self.service} · {self.reservation}"

class Payment(models.Model):
    METHODS = [("pix","Pix"),("card","Cartão"),("cash","Dinheiro"),("transfer","Transferência")]
    STATUS = [("pending","Pendente"),("paid","Pago"),("refunded","Estornado")]
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name="payments", verbose_name="Reserva")
    amount = models.DecimalField("Valor", max_digits=10, decimal_places=2)
    method = models.CharField("Forma", max_length=20, choices=METHODS, default="pix")
    status = models.CharField("Status", max_length=20, choices=STATUS, default="pending")
    paid_at = models.DateTimeField("Data do pagamento", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Pagamento {self.pk} · {self.reservation.guest}"

class AuditLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=120)
    details = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created_at"]
    def __str__(self): return f"{self.action} · {self.created_at:%d/%m/%Y %H:%M}"
