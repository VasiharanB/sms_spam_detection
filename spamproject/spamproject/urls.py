from django.contrib import admin
from django.urls import path
from spamapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('predict/', views.predict, name='predict'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('download-report/', views.download_report, name='download_report'),
    path('feedback/', views.feedback, name='feedback'),
]