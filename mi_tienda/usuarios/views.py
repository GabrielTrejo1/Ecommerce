from django.shortcuts import render
from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from .serializers import UserRegistrationSerializer
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    """
    Serializer simple para devolver información básica del usuario.
    Puedes usarlo en lugar de construir el dict manualmente.
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email']
        read_only_fields = ['id']

# Versión alternativa usando UserSerializer
class RegisterViewAlternativa(generics.CreateAPIView):
    """
    Misma funcionalidad pero usando un serializer dedicado
    para formatear la respuesta del usuario.
    """
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]
    
    def create(self, request, *args, **kwargs):
        # Validar y crear usuario
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        # Generar tokens JWT
        refresh = RefreshToken.for_user(user)
        
        # Usar UserSerializer para formatear datos del usuario
        user_data = UserSerializer(user).data
        
        # Respuesta
        return Response({
            'message': 'Usuario registrado exitosamente',
            'user': user_data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token)
            }
        }, status=status.HTTP_201_CREATED)