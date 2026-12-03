
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import *
from AppointmentApp.models import Appointment


# Register your models here.

# admin.site.register(User)
# admin.site.register(Doctor)


@admin.register(User)
class UserAdminPerso(UserAdmin):

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Information", {
            'fields': ("email", "first_name", "last_name")
        }),
    )


class AppointmentStocked(admin.StackedInline):
    model = Appointment
    extra = 1


class DoctorPersoClass(admin.ModelAdmin):

    inlines = [AppointmentStocked]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)

        return super().save_model(request, obj, form, change)


class PatientPersoClass(admin.ModelAdmin):

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)

        return super().save_model(request, obj, form, change)


# Liste des appointments inside doctors
admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient, PatientPersoClass)
admin.site.register(Specialty)
