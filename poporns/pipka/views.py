from tkinter.font import names
from django.shortcuts import render
from django.http import HttpResponse, HttpResponseBadRequest
from .forms import UserForm
from .models import Person

persons = Person.objects.all()
# persons.delete()
for person in persons:
    print(f"{person.id}.{person.name} ({person.email}) - {person.age} лет")

def index(request):
    return render(request, 'user_form.html')

def user_info(request):
    name = request.POST.get('name', 'Undefined')
    age = request.POST.get('age', 1)
    email = request.POST.get('email', 'ds')
    data = {'name': name, 'age': age, 'email': email}

    if Person.objects.filter(email=email).exists():
        user = Person.objects.filter(email=email).update(name=name, age=age)
    else:
        user = Person(name=name, age=age, email=email)
        user.save()

    return render(request, 'profile.html', context=data)
