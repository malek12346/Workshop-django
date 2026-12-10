from django.contrib import admin
from django.urls import path
from AccountApp.views import hello, doctor_list
urlpatterns = [
  #  path('admin/', admin.site.urls),
  path('home/<str:name>/',hello,name='hello'),
  path('doctors/', doctor_list, name='doctor_list')
]
