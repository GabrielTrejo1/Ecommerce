from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile  # Asumiendo que tendrás un modelo UserProfile


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer para registro de nuevos usuarios.
    Maneja validaciones personalizadas y creación automática del UserProfile.
    """
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm']
        extra_kwargs = {
            'password': {
                'write_only': True, 
                'min_length': 8,
                'error_messages': {
                    'min_length': 'La contraseña debe tener al menos 8 caracteres.'
                }
            }
        }
    
    def validate_username(self, value):
        """
        Valida que el username no contenga espacios y sea único.
        """
        # Verificar espacios
        if ' ' in value:
            raise serializers.ValidationError("El nombre de usuario no puede contener espacios.")
        
        # Verificar si ya existe
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Este nombre de usuario ya está en uso.")
        
        return value
    
    def validate_email(self, value):
        """
        Valida que el email sea único.
        """
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Ya existe una cuenta con este email.")
        
        return value
    
    def validate(self, attrs):
        """
        Valida que las contraseñas coincidan.
        Este método se ejecuta después de las validaciones individuales de campos.
        """
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Las contraseñas no coinciden.")
        
        return attrs
    
    def create(self, validated_data):
        """
        Crea un nuevo usuario y su perfil asociado.
        """
        # Remover password_confirm ya que no se debe guardar en la base de datos
        validated_data.pop('password_confirm')
        
        # Crear usuario usando create_user() para que Django encripte automáticamente la contraseña
        user = User.objects.create_user(**validated_data)
        
        # Crear UserProfile vacío asociado al usuario
        UserProfile.objects.create(user=user)
        
        return user