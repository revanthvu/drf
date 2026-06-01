from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .api_exceptions import StudentNotFoundException
from .student_serializer import StudentSerializer
from .models import Student

# Create your views here.

@api_view(['GET','POST','PUT','DELETE'])
def student_view(request):
    if request.method=='POST' :
        data=request.data
        student_serializer=StudentSerializer(data=data)
        if student_serializer.is_valid():
            student_serializer.save()
            return Response(student_serializer.data)
        else:
            return Response(student_serializer.errors)
    else:
        return Response(student_serializer.errors)


@api_view(['PUT'])
def update_student(request,id):
    student_object=Student.objects.get(id=id)
    student_serializer=StudentSerializer(
        student_object,request.data
    )
    if student_serializer.is_valid():
        student_serializer.save()
        return Response({
            "message":"Student updated successfully",
            "new data":student_serializer.data
        })
    return Response(student_serializer.errors)


@api_view(['DELETE'])
def delete_student_by_id(request,id):
    student_object=Student.objects.get(id=id)
    if student_object is not None:
        student_object.delete()
        return Response("deleted successfully")
    return Response({"message":"invalid student id"})

@api_view(['GET'])
def view_all_students(request):
    student_object=Student.objects.all()
    serializer=StudentSerializer(student_object,many=True)
    return Response(serializer.data)

@api_view(['GET'])
def view_by_id(request,id):
    try:
        student_object=Student.objects.get(id=id)

    except Exception as e:
        raise StudentNotFoundException()
    serializer=StudentSerializer(student_object)
    return Response(serializer.data)

