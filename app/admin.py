from django.contrib import admin  # Importa el módulo de administración de Django
from .models import Pacientes, Resultado_de_examenes, Acc  # Importa los modelos a registrar en el panel de administración

# Clase de configuración para el modelo Pacientes en el panel de administración
class PacientesAdmin(admin.ModelAdmin):
    """
    Configuración personalizada para el modelo 'Pacientes' en el panel de administración de Django.
    
    - readonly_fields: Define los campos que serán de solo lectura en el panel de administración.
    """
    readonly_fields = ("fecha",)  # 'fecha' solo podrá visualizarse pero no editarse desde el panel de administración

# Registrar modelos en el panel de administración de Django
admin.site.register(Pacientes, PacientesAdmin)  # Registra 'Pacientes' con configuración personalizada
admin.site.register(Resultado_de_examenes)  # Registra 'Resultado_de_examenes' sin configuración personalizada
admin.site.register(Acc)  # Registra 'Acc' sin configuración personalizada
