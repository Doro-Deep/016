from django.contrib import admin
from .models import Attraction, Reservation


class AttractionAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'address', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description', 'address']


class ReservationAdmin(admin.ModelAdmin):
    list_display = ['user', 'attraction', 'reservation_date', 'visitor_count', 'status', 'created_at']
    list_filter = ['status', 'created_at', 'reservation_date']
    search_fields = ['user__username', 'attraction__name', 'contact_phone']


admin.site.register(Attraction, AttractionAdmin)
admin.site.register(Reservation, ReservationAdmin)
