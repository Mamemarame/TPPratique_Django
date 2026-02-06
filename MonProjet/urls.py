# """
# URL configuration for MonProjet project.
#
# The `urlpatterns` list routes URLs to views. For more information please see:
#     https://docs.djangoproject.com/en/6.0/topics/http/urls/
# Examples:
# Function views
#     1. Add an import:  from my_app import views
#     2. Add a URL to urlpatterns:  path('', views.home, name='home')
# Class-based views
#     1. Add an import:  from other_app.views import Home
#     2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
# Including another URLconf
#     1. Import the include() function: from django.urls import include, path
#     2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
# """
# from django.contrib import admin
# from django.urls import path
#
# from monapp.views import index, accueil, contact, a_propos
#
# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', index, name='index'),
#     path('accueil/', accueil ,name='accueil'),
# path('contact/', contact, name='contact'),
#     path('a_propos/', a_propos, name='a_propos'),
# ]
from django.contrib import admin
from django.urls import path, include # N'oubliez pas l'import de 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('monapp.urls')), # On branche monapp ici
]