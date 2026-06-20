from django.urls import path
from . import views
urlpatterns = [
    path('', views.login, name='login'),
    
    path('register/', views.register, name='register'),


    # User
    path('user-login/', views.user_login, name='user_login'),
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
    path('events/', views.events, name='events'),
    path('book-event/', views.book_event, name='book_event'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('delete-booking/', views.delete_booking, name='delete_booking'),
    path('cancel-booking/<int:id>/', views.cancel_booking,name='cancel_booking'),
    path('logout/',views.logout_user,name='logout_user'),
    # Admin
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('create-event/', views.create_event, name='create_event'),
    path('add-event/', views.add_event, name='add_event'),
    path('registered-details/', views.registered_details, name='registered_details'),
    path('delete-event/<int:id>/', views.delete_event, name='delete_event'),
    path('delete-events/', views.delete_event_list, name='delete_event_list'),
]   