from django.urls import path
from .views import hello,django,admin_panel

urlpatterns = [
    path('', hello),
    path('django/',django),
    path('django/admin/',admin_panel)
]
