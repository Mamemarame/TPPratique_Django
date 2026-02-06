from django.http import HttpResponse
from django.shortcuts import render


# Create your views here.
def index(request):
   return HttpResponse("<h1> BIENVENUE </h1>")
# def accueil(request):
#     return render (request,"monapp/accueil.html")
# def contact(request):
#     return render(request,"monapp/contact.html")


from django.shortcuts import render

def accueil(request):
    return render(request, 'monapp/accueil.html')

def a_propos(request):
    return render(request, 'monapp/a_propos.html')

def contact(request):
    return render(request, 'monapp/contact.html')