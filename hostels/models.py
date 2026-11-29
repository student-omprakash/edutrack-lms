from django.db import models
from django.conf import settings


class Hostel(models.Model):
    HOSTEL_TYPES = [
        ('Boys', "Boys' Hostel"),
        ('Girls', "Girls' Hostel"),
        ('Co-ed', "Co-ed Resident Hall"),
    ]
    name = models.CharField(max_length=150)
    hostel_type = models.CharField(max_length=10, choices=HOSTEL_TYPES, default='Boys')
    warden_name = models.CharField(max_length=100)
    warden_phone = models.CharField(max_length=20, blank=True)
    warden_email = models.EmailField(blank=True)
    address = models.CharField(max_length=255, default='Campus Residential Zone')
    description = models.TextField(blank=True)

    def total_capacity(self):
        return sum(room.capacity for room in self.rooms.all())

    def total_occupied(self):
        return sum(room.current_occupancy for room in self.rooms.all())

    def available_beds(self):
        return max(0, self.total_capacity() - self.total_occupied())

    def __str__(self):
        return f"{self.name} ({self.get_hostel_type_display()})"


class Room(models.Model):
    ROOM_TYPES = [
        ('Single', 'Single Bed AC'),
        ('Double', 'Double Sharing'),
        ('Triple', 'Triple Sharing'),
    ]
    hostel = models.ForeignKey(Hostel, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.CharField(max_length=20)
    floor = models.PositiveIntegerField(default=1)
    room_type = models.CharField(max_length=10, choices=ROOM_TYPES, default='Double')
    capacity = models.PositiveIntegerField(default=2)
    current_occupancy = models.PositiveIntegerField(default=0)
    fee_per_semester = models.DecimalField(max_digits=10, decimal_places=2, default=25000.00)
    amenities = models.CharField(max_length=255, default='Wi-Fi, Study Table, Wardrobe, Attached Bathroom')

    class Meta:
        unique_together = ['hostel', 'room_number']
        ordering = ['hostel', 'room_number']

    def is_available(self):
        return self.current_occupancy < self.capacity

    def vacancies(self):
        return max(0, self.capacity - self.current_occupancy)

    def __str__(self):
        return f"{self.hostel.name} - Room {self.room_number} ({self.vacancies()} beds left)"


class HostelAllocation(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Application Pending'),
        ('Allocated', 'Allocated & Active'),
        ('Rejected', 'Rejected'),
        ('Vacated', 'Vacated / Completed'),
    ]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='hostel_allocations')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='allocations')
    application_date = models.DateTimeField(auto_now_add=True)
    allocated_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='Pending')
    remarks = models.TextField(blank=True)

    class Meta:
        ordering = ['-application_date']

    def __str__(self):
        return f"{self.student.username} -> {self.room} [{self.status}]"
