# app level urls.py (e.g., myapp/urls.py)
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.DashboardAPIView.as_view(), name='dashboard'),
    path('logout/', views.LogoutAPIView.as_view(), name='logout'),
]
