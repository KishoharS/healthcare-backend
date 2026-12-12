from rest_framework import serializers

from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ["id", "name", "age", "gender", "phone", "address", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_age(self, value):
        if value > 120:
            raise serializers.ValidationError("Enter a realistic age.")
        return value