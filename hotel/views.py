from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Sum, Count
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.http import JsonResponse
from .models import Guest, RoomType, Room, Reservation, HotelService, Payment, AuditLog
from .forms import GuestForm, RoomTypeForm, RoomForm, ReservationForm, HotelServiceForm, PaymentForm

@login_required
def dashboard(request):
    today=timezone.localdate()
    reservations=Reservation.objects.select_related("guest","room","room__room_type")
    occupied=Room.objects.filter(status="occupied").count()
    total_rooms=Room.objects.count()
    revenue=Payment.objects.filter(status="paid").aggregate(v=Sum("amount"))["v"] or 0
    context={
      "total_rooms":total_rooms,"available_rooms":Room.objects.filter(status="available").count(),
      "occupied_rooms":occupied,"total_guests":Guest.objects.count(),
      "today_arrivals":reservations.filter(check_in=today).exclude(status="cancelled"),
      "today_departures":reservations.filter(check_out=today).exclude(status="cancelled"),
      "upcoming":reservations.filter(check_in__gte=today).exclude(status="cancelled")[:7],
      "revenue":revenue,"occupancy":round(occupied/total_rooms*100) if total_rooms else 0,
      "recent":reservations[:5],
    }
    return render(request,"hotel/dashboard.html",context)

CONFIG={
 "hospedes":(Guest,"Hóspedes",GuestForm,[]),
 "quartos":(Room,"Quartos",RoomForm,["room_type"]),
 "categorias":(RoomType,"Categorias de quarto",RoomTypeForm,[]),
 "reservas":(Reservation,"Reservas",ReservationForm,["guest","room"]),
 "servicos":(HotelService,"Serviços",HotelServiceForm,[]),
 "pagamentos":(Payment,"Pagamentos",PaymentForm,["reservation","reservation__guest"]),
}
@login_required
def listing(request,kind):
    if kind not in CONFIG: return redirect("dashboard")
    model,title,form_cls,related=CONFIG[kind]
    qs=model.objects.all()
    if related: qs=qs.select_related(*related)
    term=request.GET.get("q","").strip()
    if term:
      from django.db.models import Q
      lookups={
       "hospedes":Q(full_name__icontains=term)|Q(phone__icontains=term)|Q(email__icontains=term),
       "quartos":Q(number__icontains=term)|Q(room_type__name__icontains=term),
       "categorias":Q(name__icontains=term),
       "reservas":Q(guest__full_name__icontains=term)|Q(room__number__icontains=term),
       "servicos":Q(name__icontains=term),
       "pagamentos":Q(reservation__guest__full_name__icontains=term),
      }
      qs=qs.filter(lookups[kind])
    return render(request,"hotel/list.html",{"objects":qs,"kind":kind,"title":title,"q":term})
@login_required
def create(request,kind):
    if kind not in CONFIG:return redirect("dashboard")
    model,title,form_cls,related=CONFIG[kind]
    form=form_cls(request.POST or None)
    if request.method=="POST" and form.is_valid():
      obj=form.save()
      if kind=="reservas" and obj.status=="checked_in": obj.room.status="occupied"; obj.room.save(update_fields=["status"])
      AuditLog.objects.create(user=request.user,action=f"Cadastro: {title}",details=str(obj))
      messages.success(request,"Registro cadastrado com sucesso!")
      return redirect("listing",kind=kind)
    return render(request,"hotel/form.html",{"form":form,"kind":kind,"title":f"Novo(a) {title[:-1] if title.endswith('s') else title}"})
@login_required
def update(request,kind,pk):
    if kind not in CONFIG:return redirect("dashboard")
    model,title,form_cls,related=CONFIG[kind]
    obj=get_object_or_404(model,pk=pk)
    form=form_cls(request.POST or None,instance=obj)
    if request.method=="POST" and form.is_valid():
      form.save(); AuditLog.objects.create(user=request.user,action=f"Edição: {title}",details=str(obj))
      messages.success(request,"Registro atualizado com sucesso!"); return redirect("listing",kind=kind)
    return render(request,"hotel/form.html",{"form":form,"kind":kind,"title":f"Editar {title}"})
@login_required
def delete(request,kind,pk):
    if kind not in CONFIG:return redirect("dashboard")
    model,title,form_cls,related=CONFIG[kind]
    obj=get_object_or_404(model,pk=pk)
    if request.method=="POST":
      AuditLog.objects.create(user=request.user,action=f"Exclusão: {title}",details=str(obj))
      obj.delete(); messages.success(request,"Registro excluído."); return redirect("listing",kind=kind)
    return render(request,"hotel/delete.html",{"obj":obj,"kind":kind})
def signup(request):
    if request.user.is_authenticated:return redirect("dashboard")
    form=UserCreationForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
      user=form.save(); login(request,user); return redirect("dashboard")
    return render(request,"registration/signup.html",{"form":form})
@login_required
def room_board(request):
    rooms=Room.objects.select_related("room_type").all()
    return render(request,"hotel/room_board.html",{"rooms":rooms})
