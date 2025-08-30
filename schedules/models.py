from django.db import models

# Create your models here.
from django.db import models
from routes.models import Route  # Import the Route model from the other app
from users.models import CustomUser # Import the CustomUser model

# Create your models here.
class Schedule(models.Model):
    # Link this schedule to a specific Route
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    # Link this schedule to a Driver (who is a type of CustomUser)
    driver = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'role': 'DRIVER'})
    # The time the bus starts this route
    start_time = models.TimeField()
    # The estimated total time to complete the full route (useful for predicting arrival times at later stops)
    duration = models.DurationField()

    def __str__(self):
        return f"{self.route} at {self.start_time}"