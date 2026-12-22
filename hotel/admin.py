from django.contrib import admin
from .models import Guest, RoomType, Room, Reservation, HotelService, ServiceUse, Payment, AuditLog
admin.site.register([Guest,RoomType,Room,Reservation,HotelService,ServiceUse,Payment,AuditLog])
