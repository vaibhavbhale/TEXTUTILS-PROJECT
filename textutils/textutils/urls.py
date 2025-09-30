"""
URL configuration for textutils project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from .import views
'''
code for :personal navigator
urlpatterns =[
    path('admin/', admin.site.urls),
    path('', views.index,name='index'),
    path('about/', views.about,name='about') #endpoint
]'''
 
'''
#code for :pipeline
#code for :template
urlpatterns = [
   path('', views.index, name='index'),
  path('removepunctuation/', views.removepunctuation, name='removepunctuation'),
    path('capfirst/', views.capfirst, name='capfirst'),
    path('newlineremove/', views.newlineremove, name='newlineremove'),
    path('spaceremove/', views.spaceremove, name='spaceremove'),
    path('charcount/', views.charcount, name='charcount'),
]
'''
#code for :Backend ,revamping
urlpatterns =[
    path('', views.index, name='home'), 
    path('index2/', views.index2, name='index2'),     
    path('analyze/', views.analyze, name='analyze'),
     path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
