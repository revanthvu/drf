from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
    def validate_name(self,value):
        data=Student.objects.filter(name=value)
        if data.exists():
            raise serializers.ValidationError("Student with this name already exists in database please choose another one")
        return value

    def validate_number(self,value):
        data=Student.objects.filter(number=value)
        if not value.startswith("91"):
            raise serializers.ValidationError("phone number must starts with 91")
        return value