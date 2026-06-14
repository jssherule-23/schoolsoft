from django.urls import path
from . import views

urlpatterns = [
    path('', lambda request: HttpResponse("Student module ready")),
    #path('get-divisions/', views.get_divisions, name='get_divisions'),
   # path('', views.student_list, name='student_list'),  # or your default view
]
