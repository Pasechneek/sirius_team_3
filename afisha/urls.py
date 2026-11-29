from django.urls import path

from . import views

app_name = 'afisha'
urlpatterns = [
    path('', views.AfishaIndexView.as_view(), name='index'),
    path('event/<str:event_id>/', views.EventDetailView.as_view(), name='event_detail'),
]
