from django.urls import path
from . import views

urlpatterns = [
    path('', views.hostel_list, name='hostel_list'),
    path('<int:pk>/', views.hostel_detail, name='hostel_detail'),
    path('add/', views.add_hostel, name='add_hostel'),
    path('bookings/', views.my_bookings, name='my_bookings'),
    path('bookings/<int:pk>/<str:status>/', views.update_booking_status, name='update_booking_status'),
    path('roommates/', views.roommate_list, name='roommate_list'),
]