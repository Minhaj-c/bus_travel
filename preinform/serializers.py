from rest_framework import serializers
from .models import PreInform

class PreInformSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreInform
        fields = ['id', 'source_stop', 'destination_stop', 'planned_datetime', 'number_of_passengers', 'created_at']