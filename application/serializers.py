from rest_framework import serializers
from django.contrib.auth.models import Group,User,Permission

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ['id', 'name']

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'password',
            'email',
        
        ]
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data.get('email', '')
        )
        return user
    
class Assigngroupserializer(serializers.Serializer):
    user=serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    group=serializers.PrimaryKeyRelatedField(queryset=Group.objects.all())

class permissionSerializer(serializers.ModelSerializer):
    class Meta:
        model=Permission
        fields=['id','name','codename']

class AssignPermissionSerializer(serializers.Serializer):
    group=serializers.PrimaryKeyRelatedField(queryset=Group.objects.all())
    permission=serializers.PrimaryKeyRelatedField(queryset=Permission.objects.all())