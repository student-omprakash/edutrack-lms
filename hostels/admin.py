from django.contrib import admin
from .models import Hostel, Room, HostelAllocation


class RoomInline(admin.TabularInline):
    model = Room
    extra = 2


@admin.register(Hostel)
class HostelAdmin(admin.ModelAdmin):
    list_display = ['name', 'hostel_type', 'warden_name', 'warden_phone']
    list_filter = ['hostel_type']
    inlines = [RoomInline]


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['hostel', 'room_number', 'room_type', 'capacity', 'current_occupancy', 'fee_per_semester']
    list_filter = ['hostel', 'room_type']


@admin.register(HostelAllocation)
class HostelAllocationAdmin(admin.ModelAdmin):
    list_display = ['student', 'room', 'application_date', 'allocated_date', 'status']
    list_filter = ['status', 'room__hostel']
    search_fields = ['student__username', 'room__room_number']
