from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('project/<slug:slug>/',views.project_details,name='project_details')
]