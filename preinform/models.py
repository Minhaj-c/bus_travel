from django.db import models
from routes.models import BusStop  # We still need to know the stops

class PreInform(models.Model):
    # REMOVED the passenger field. No user account needed!

    # The stop where the passenger wants to get ON the bus
    source_stop = models.ForeignKey(BusStop, on_delete=models.CASCADE, related_name='preinform_source')
    # The stop where the passenger wants to get OFF the bus
    destination_stop = models.ForeignKey(BusStop, on_delete=models.CASCADE, related_name='preinform_destination')
    # The date and time the passenger plans to travel
    planned_datetime = models.DateTimeField()
    # How many people are in the party? Default to 1.
    number_of_passengers = models.PositiveSmallIntegerField(default=1)

    # Automatically set the date when this pre-inform is created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # We can't use a username anymore, so we just describe the journey
        return f"Journey from {self.source_stop} to {self.destination_stop} at {self.planned_datetime} for {self.number_of_passengers} passenger(s)"