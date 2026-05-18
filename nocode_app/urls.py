from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import landing_view, CustomLoginView, contenido_view, register_view

urlpatterns = [
    path('', landing_view, name='landing'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('contenido/', contenido_view, name='contenido'),
    path('register/', register_view, name='register'),
]