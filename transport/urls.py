from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='transport-home'),
    path('export-pdf/', views.export_routes_to_pdf, name='export_routes_pdf'),
]