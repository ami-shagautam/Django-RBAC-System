from urllib import request

from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import Group, Permission,User
from .serializers import LoginSerializer,GroupSerializer,UserSerializer,Assigngroupserializer,AssignPermissionSerializer ,permissionSerializer
from rest_framework_simplejwt.tokens import RefreshToken
# Create your views here.

class loginAPIView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']

            user = authenticate(
                username=username,
                  password=password)
            
            if user:
                refresh = RefreshToken.for_user(user)

                return Response({
                    "message": "Login successful",
                    "access": str(refresh.access_token),
                    "refresh": str(refresh)
                })

            return Response(
                {"message":"Invalid credentials"},
                status=401
            )

        return Response(
            serializer.errors,
            status=400
        )
                

class GroupAPIView(APIView):
    def post(self,request):
        if not request.user.is_superuser:
            return Response(
                {
                    "message":"Only superadmin can create groups"
                },
                status=403
            )

        serializer=GroupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
    
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)   
    
    def get(self,request):
        groups=Group.objects.all()
        serializer=GroupSerializer(groups,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    
class UserAPIView(APIView):
    def post(self,request):
        if not request.user.is_superuser:

            return Response(
                {
                    "message":"Only superadmin can create staff"
                },
                status=403
            )

        serializer=UserSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.save()    

            return Response({
            "message":"staff created successfully",
            "username": user.username,
            "email": user.email,
            }, status=status.HTTP_201_CREATED)
    
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    
class AssignGroupAPIView(APIView):
    def post(self,request):
        if not request.user.is_superuser:

            return Response(
                {
                    "message":"Only superadmin can assign groups"
                },
                status=403
            )
        serializer=Assigngroupserializer(data=request.data)
        if serializer.is_valid():
            user=serializer.validated_data['user']
            group=serializer.validated_data['group']
            user.groups.add(group)
            return Response({"message":"group assigned successfully"},status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):

        users = User.objects.all()

        data = []

        for user in users:
            groups = user.groups.all()

            data.append({
                "user_id": user.id,
                "username": user.username,
                "groups": [
                    {
                        "id": group.id,
                        "name": group.name
                    }
                    for group in groups
                ]
            })

        return Response(
            data,
            status=status.HTTP_200_OK
        )
    
class permissionAPIView(APIView):
    def get(self,request):
        permission=Permission.objects.all()
        serializer=permissionSerializer(permission,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    

class EmployeeAPIView(APIView):
    def post(self, request):

        if not request.user.is_authenticated:
            return Response(
                {"message": "Authentication required."},
                status=status.HTTP_401_UNAUTHORIZED
            )
        username = request.data.get("username")
        email = request.data.get("email")

        if username != request.user.username or email != request.user.email:
            return Response(
                {"message": "Username or email does not match the authenticated user."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not request.user.has_perm("application.manage_employee"):
            return Response(
                {"message": "You do not have permission to manage employees."},
                status=status.HTTP_403_FORBIDDEN
            )

        return Response(
            {"message": "Permission granted."},
            status=status.HTTP_200_OK
        )

class ApproveLeaveAPIView(APIView):
    def post(self,request):
        print("Logged in user:", request.user.username)
        print("User permissions:", request.user.get_all_permissions())

        if not request.user.is_authenticated:
            return Response(
                {"message": "Authentication required."},
                status=status.HTTP_401_UNAUTHORIZED
            )
        username = request.data.get("username")
        email = request.data.get("email")

        if username != request.user.username or email != request.user.email:
            return Response(
                {"message": "Username or email does not match the authenticated user."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not request.user.has_perm('application.approve_leave'):
            return Response({"message":"you do not have permission to approve leave"},status=status.HTTP_403_FORBIDDEN)
        
        return Response({"message":"permission granted"},status=status.HTTP_200_OK)
    

class ViewSalaryAPIView(APIView):
    def post(self,request):
        print("Logged in user:", request.user.username)
        print("User permissions:", request.user.get_all_permissions())

        if not request.user.is_authenticated:
            return Response(
                {"message": "Authentication required."},
                status=status.HTTP_401_UNAUTHORIZED
            )
        username = request.data.get("username")
        email = request.data.get("email")

        if username != request.user.username or email != request.user.email:
            return Response(
                {"message": "Username or email does not match the authenticated user."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not request.user.has_perm('application.view_salary'):
            return Response({"message":"you do not have permission to view salary"},status=status.HTTP_403_FORBIDDEN)
        return Response({"message":"permission granted"},status=status.HTTP_200_OK)
    
      
class AssignPermissionAPIView(APIView):

        def post(self,request):
          
            if not request.user.is_superuser:

             return Response(
                {
                    "message":"Only superadmin can assign permission"
                },
                status=403
            )

            serializer=AssignPermissionSerializer(data=request.data)
            if serializer.is_valid():
                group=serializer.validated_data['group']
                permission=serializer.validated_data['permission']
                group.permissions.add(permission)
                return Response({"message":"permission assigned successfully"},status=status.HTTP_200_OK)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
        
        def get(self, request):

         groups = Group.objects.all()

         data = []

         for group in groups:

                permissions = group.permissions.all()

                data.append({
                    "group_id": group.id,
                    "group_name": group.name,
                    "permissions": [
                        {
                            "id": permission.id,
                            "name": permission.name,
                            "codename": permission.codename
                        }
                        for permission in permissions
                    ]
                })

         return Response(
            data,
            status=status.HTTP_200_OK
        )
     

