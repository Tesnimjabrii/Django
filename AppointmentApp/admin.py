
from django.contrib import admin
from django.utils import timezone
from datetime import timedelta

from .models import Appointment


class DateAppointmentFiltre(admin.SimpleListFilter):
    title = "date de rdv"
    parameter_name = 'filtre'

    def lookups(self, request, model_admin):
        return [
            ("today", "TODAY"),
            ("upcoming", "Upcoming"),
            ("week", "THIS week")
        ]

    def queryset(self, request, queryset):
        today = timezone.now()

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today.date())

        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=today)

        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=7)
            return queryset.filter(
                appointment_date__gte=start,
                appointment_date__lt=end
            )

        return queryset


@admin.action(description="make them confirmed")
def confirmed_appointment(model, req, queryset):
    queryset.update(status="CONFIRMED")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    actions = [confirmed_appointment]

    list_display = ('reason', 'status', 'duration_minutes', 'appointment_date')

    list_filter = ("reason", "appointment_date", DateAppointmentFiltre)

    list_editable = ('status',)

    search_fields = ('status', 'reason')

    ordering = ('-appointment_date',)

    list_per_page = 2

    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status', 'prescription')
        }),
        ('Date + Duration', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('Patients / Doctors', {
            'fields': ('doctor', 'patient')
        }),
        ('Planification', {
            'fields': ("created_at", "updated_at")
        })
    )

    readonly_fields = ('created_at', 'updated_at')
