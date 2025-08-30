from django.shortcuts import render
from django.apps import apps  # Import this to get the model
from rest_framework import generics
from .models import PreInform
from .serializers import PreInformSerializer

def home_page(request):
    # Get the BusStop model from the 'routes' app without a direct import
    BusStop = apps.get_model('routes', 'BusStop')
    
    # Get all bus stops from the database
    bus_stops = BusStop.objects.all()
    # Pass them to the template
    context = {'bus_stops': bus_stops}
    return render(request, 'preinform/home.html', context)

class PreInformListCreateView(generics.ListCreateAPIView):
    queryset = PreInform.objects.all()
    serializer_class = PreInformSerializer