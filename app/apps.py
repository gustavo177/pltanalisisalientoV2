from django.apps import AppConfig  # Importa la clase base para la configuración de aplicaciones en Django

class AppConfig(AppConfig):
    """
    Configuración de la aplicación 'app' en Django.
    
    - `default_auto_field`: Define el tipo de campo automático predeterminado para las claves primarias.
    - `name`: Especifica el nombre de la aplicación dentro del proyecto.
    """
    
    default_auto_field = 'django.db.models.BigAutoField'  # Usa BigAutoField como clave primaria por defecto
    name = 'app'  # Nombre de la aplicación registrado en INSTALLED_APPS
