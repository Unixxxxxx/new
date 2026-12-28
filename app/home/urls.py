from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [

    path('', views.home, name='home'),

    path('add/', views.add_description, name='add_description'),

    path('description/<int:id>/', views.description_detail,
         name='description_detail'),

]
