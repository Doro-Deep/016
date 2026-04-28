from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('attraction/<int:pk>/', views.attraction_detail, name='attraction_detail'),
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path('reservation/<int:attraction_id>/', views.make_reservation, name='make_reservation'),
    path('my-reservations/', views.my_reservations, name='my_reservations'),
    path('cancel-reservation/<int:reservation_id>/', views.cancel_reservation, name='cancel_reservation'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/attractions/', views.admin_attractions, name='admin_attractions'),
    path('admin/attraction/add/', views.admin_attraction_add, name='admin_attraction_add'),
    path('admin/attraction/<int:pk>/edit/', views.admin_attraction_edit, name='admin_attraction_edit'),
    path('admin/attraction/<int:pk>/delete/', views.admin_attraction_delete, name='admin_attraction_delete'),
    path('admin/reservations/', views.admin_reservations, name='admin_reservations'),
    path('admin/reservation/<int:pk>/approve/', views.admin_reservation_approve, name='admin_reservation_approve'),
    path('admin/reservation/<int:pk>/reject/', views.admin_reservation_reject, name='admin_reservation_reject'),
]
