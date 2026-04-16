from django.urls import path
from app2.views import *
app_name='rcb'
urlpatterns=[
    path('virat/',virat,name='virat'),
]