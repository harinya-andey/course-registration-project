from django.shortcuts import render
from .forms import RegistrationForm
from .models import Registration

def register(request):

    form = RegistrationForm()

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()

    return render(request, 'register.html', {'form': form})


def display(request):

    data = Registration.objects.all()

    return render(request, 'display.html', {'data': data})