from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    nombre = models.CharField(max_length = 30, blank = True)
    apellido = models.CharField(max_length = 30, blank = True)
    telefono = models.CharField(max_length = 30, blank = True)
    direccion = models.CharField(max_length = 100, blank = True)
    codigo_postal = models.CharField(max_length = 20, blank = True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        if self.nombre and self.apellido:
            return f'{self.nombre} {self.apellido}'
        return f'Perfil de {self.user.username}'

