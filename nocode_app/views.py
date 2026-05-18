from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from .forms import CustomUserCreationForm

# 1. Vista de la Landing Page (Pública) - Usa index.html como me muestra tu árbol
def landing_view(request):
    return render(request, 'nocode_app/index.html')

# 2. Vista del Login
class CustomLoginView(LoginView):
    template_name = 'nocode_app/login.html'

# 3. Vista de Contenido (Protegida)
@login_required
def contenido_view(request):
    return render(request, 'nocode_app/contenido.html')

def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("contenido")
    else:
        form = CustomUserCreationForm()

    return render(request, "nocode_app/register.html", {"form": form})