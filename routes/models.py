from django.db import models


# Create your models here.
class BusStop(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

class Route(models.Model):
    number = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    stops = models.ManyToManyField(BusStop, through='RouteStop')

    def __str__(self):
        return f"Route {self.number}: {self.name}"

class RouteStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    stop = models.ForeignKey(BusStop, on_delete=models.CASCADE)
    order = models.IntegerField() # The sequence of the stop (1st, 2nd, 3rd...)

    class Meta:
        ordering = ['order'] # This tells Django to always order stops by their sequence

    def __str__(self):
        return f"Stop {self.order} on {self.route}: {self.stop}"