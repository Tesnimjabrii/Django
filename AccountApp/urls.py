from .views import *
from django.urls import path
urlpatterns = [
    path('home/<str:name>', home, name="homePage"),
    path('specialities/',ListSpecialitiesView.as_view(),name="listeSpecialities" ),
    path('specialities/<int:id>/', detailSpecialities, name="detailSpeciality"),
    path('specialities/create/', AddSpecialityView.as_view(), name="addSpeciality"),
]