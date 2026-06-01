import jwt
# Create your views here.
from rest_framework.response import Response
from rest_framework.decorators import api_view
SECRET_KEY = 'django-insecure-ez-f(azisg)qe7v6t9!+-er!nz=f+)ldz11jwaiw4y2r1ag%%b'
from drf_config import settings
from .models import Usermodel
from .user_serializer import UserSerializer

def is_authenticated(func):
    def wrapper(request):
        auth_header=request.headers.get('Authorization')
        if auth_header is None:
            return Response({"message":"Token is missing"})
        else:
            token=auth_header.split(" ")[1]
            decoded_token=jwt.decode(
                token,
                SECRET_KEY,
                algorithms=["HS256"]
            )
            print(decoded_token)
            user=Usermodel.objects.filter(email=decoded_token['email'])
            if user.exists():
                return func(request)
            return Response({
                "message":"Invalid Token"
            })
    return wrapper

@api_view(['POST'])
def register(request):
    try:
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
    except Exception as e:
        return Response({"error":str(e)})

@api_view(['POST'])
def login(request):
    check_email=Usermodel.objects.filter(email=request.data['email'])
    if not check_email.exists():
        return Response({"error":"Email doesn't exist"})
    if check_email.first().password==request.data['password']:
        payload={
            "email":check_email.first().email,
            "password":check_email.first().password
        }
        token=jwt.encode(
            payload,
            SECRET_KEY,
            algorithm='HS256'
        )
        return Response({
            "message":"Login Successful",
            "token":token
        })
    return Response({
        "message":"Given password is not correct"
    })


@api_view(['GET'])
@is_authenticated
def profile(request):
    return Response({
        "message":"Welcome"
    })