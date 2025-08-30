from django.urls import path
from .views import PreInformListCreateView
from .views import PreInformListCreateView, home_page

urlpatterns = [
    path('', home_page, name='home-page'),
    path('api/preinforms/', PreInformListCreateView.as_view(), name='preinform-list-create'),
]