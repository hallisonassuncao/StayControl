from django import forms
from .models import Guest, RoomType, Room, Reservation, HotelService, ServiceUse, Payment

class StyledModelForm(forms.ModelForm):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"
            if isinstance(field.widget, forms.DateInput): field.widget.attrs["type"] = "date"
            if isinstance(field.widget, forms.DateTimeInput): field.widget.attrs["type"] = "datetime-local"

class GuestForm(StyledModelForm):
    class Meta:
        model=Guest; fields=["full_name","email","phone","document","city","notes"]
        widgets={"notes":forms.Textarea(attrs={"rows":3})}
class RoomTypeForm(StyledModelForm):
    class Meta: model=RoomType; fields=["name","description","capacity","daily_rate","amenities"]
class RoomForm(StyledModelForm):
    class Meta: model=Room; fields=["number","room_type","floor","status","notes"]
class ReservationForm(StyledModelForm):
    class Meta:
        model=Reservation; fields=["guest","room","check_in","check_out","guests_count","status","total_amount","notes"]
        widgets={"check_in":forms.DateInput(),"check_out":forms.DateInput(),"notes":forms.Textarea(attrs={"rows":3})}
    def clean(self):
        data=super().clean()
        start,end=data.get("check_in"),data.get("check_out")
        room=data.get("room")
        if start and end and end <= start: raise forms.ValidationError("A data de saída deve ser posterior à entrada.")
        if start and end and room:
            conflicts=Reservation.objects.filter(room=room,check_in__lt=end,check_out__gt=start).exclude(status="cancelled")
            if self.instance.pk: conflicts=conflicts.exclude(pk=self.instance.pk)
            if conflicts.exists(): raise forms.ValidationError("Este quarto já possui reserva nesse período.")
        return data
class HotelServiceForm(StyledModelForm):
    class Meta: model=HotelService; fields=["name","description","price","active"]
class PaymentForm(StyledModelForm):
    class Meta: model=Payment; fields=["reservation","amount","method","status","paid_at"]
        # paid_at is optional and may be left blank
