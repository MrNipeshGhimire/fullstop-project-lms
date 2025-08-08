from ..models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from ..serializers.user_serializers import UserSerializer
from django.shortcuts import render



def index(request):
    return render(request,'index.html')

def login_page(request):
    return render(request,'auth/login.html')

def register_page(request):
    return render(request,'auth/register.html')

#jwt token generator
def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return{
        'refresh':str(refresh),
        'access' : str(refresh.access_token),   
    }



class RegisterView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        full_name = request.data.get('full_name', '').strip()
        email = request.data.get('email', '').strip()
        password = request.data.get('password', '').strip()
        role = request.data.get('role', 'student').strip()  # default role
        
        # Validate required fields
        if not full_name or not email or not password:
            return Response({"msg": "Full name, email, and password are required."},
                            status=status.HTTP_400_BAD_REQUEST)
        
        # Check if user with same email or username already exists
        if User.objects.filter(email=email).exists() or User.objects.filter(username=email).exists():
            return Response({"msg": "User with this email already exists."},
                            status=status.HTTP_400_BAD_REQUEST)
        
        # Create user using create_user to hash password properly
        user = User.objects.create_user(
            username=email,       # username set to email
            email=email,
            full_name=full_name,
            role=role,
            password=password     # create_user handles set_password internally
        )
        
        return Response({"msg": "User Registered Successfully"},
                        status=status.HTTP_201_CREATED)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('email', '').strip()
        password = request.data.get('password', '').strip()

        if not username or not password:
            return Response({
                "msg": "Username and password are required."
            }, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)

        if user is not None:
            tokens = get_tokens_for_user(user)
            print("Nipesh")
            print(tokens)
            return Response({
                "msg": "Login Successful",
                "tokens": tokens,
                # "user": UserSerializer(user).data
                "username":user.full_name
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                "msg": "Incorrect username or password."
            }, status=status.HTTP_400_BAD_REQUEST)