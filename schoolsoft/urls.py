from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('jet/', include('jet.urls', 'jet')),
    path('admin/', admin.site.urls),               # Default Django admin
    path('students/', include('students.urls')),   # Correct: students app
    path('transport/', include('transport.urls')),
]