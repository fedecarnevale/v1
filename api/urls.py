from django.urls import path
from .views import PrivateData
urlpatterns = [path('private/', PrivateData.as_view())]