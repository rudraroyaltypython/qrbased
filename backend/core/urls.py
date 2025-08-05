from django.urls import path
from . import views

urlpatterns = [
    path('table/<int:table_id>/menu/', views.menu_view, name='menu'),
    path('staff/', views.staff_dashboard, name='staff_dashboard'),
]
