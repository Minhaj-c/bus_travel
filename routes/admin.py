from django.contrib import admin

# Register your models here.
from .models import BusStop, Route, RouteStop

# Register your models here.
admin.site.register(BusStop)
admin.site.register(Route)
admin.site.register(RouteStop)