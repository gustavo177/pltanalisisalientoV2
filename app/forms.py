from django.forms import ModelForm  # Importa la clase base para formularios basados en modelos
from .models import Pacientes  # Importa el modelo 'Pacientes' para construir el formulario

class PacientesForm_Local(ModelForm):
    """
    Formulario basado en el modelo 'Pacientes'.

    - Este formulario permite la entrada de datos para los campos 'nombres', 'apellidos' y 'cedula'.
    - Se basa en ModelForm, lo que facilita la validación y generación automática de los campos del formulario.
    """
    
    class Meta:
        model = Pacientes  # Especifica que el formulario se basa en el modelo 'Pacientes'
        fields = ['nombres', 'apellidos', 'cedula']  # Define los campos que serán incluidos en el formulario
