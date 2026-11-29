from django.urls import path

from . import views

app_name = 'event'
urlpatterns = [
    path('<str:event_id>/', views.EventDetailView.as_view(), name='detail'),
]
