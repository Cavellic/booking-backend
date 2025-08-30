from django.urls import path
from . import views

urlpatterns = [
    path('booking/', views.BookingView.as_view(), name = 'booking'),
    path('events/', views.EventListCreateView.as_view(), name = 'events'),
    path('login', views.CustomTokenObtainPairView.as_view(), name = 'login')
]