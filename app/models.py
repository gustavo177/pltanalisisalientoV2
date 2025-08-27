from django.db import models
from django.contrib.auth.models import User

# ------------------ MODELO Pacientes ------------------
class Pacientes(models.Model):
    """
    Modelo que representa a un paciente en el sistema.
    
    - `nombres`: Almacena el nombre del paciente.
    - `apellidos`: Almacena los apellidos del paciente.
    - `cedula`: Identificación del paciente. Se usa `BigIntegerField` ya que puede manejar números más grandes.
    - `fecha`: Fecha de creación o modificación automática del registro.
    - `user`: Relación con el modelo de usuarios de Django (opcional).
    """

    nombres = models.CharField(max_length=50)  # Campo de texto para nombres
    apellidos = models.CharField(max_length=50)  # Campo de texto para apellidos
    cedula = models.BigIntegerField(null=True)  # Número de cédula del paciente
    fecha = models.DateTimeField(auto_now=True)  # Fecha de modificación automática

    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)  
    # Relación con el usuario (opcional)

    def __str__(self):
        return f'|ID = [{self.id}]| NOMBRE = [{self.nombres}]| FK = [{self.user.username if self.user else "N/A"}]|'
# ------------------ MODELO Acc ------------------
class Acc(models.Model):
    """
    Modelo que almacena información sobre algoritmos y su exactitud.
    
    - `nombres_algoritmo`: Nombre del algoritmo utilizado.
    - `exactitud`: Precisión del algoritmo en un análisis determinado.
    - `nombre_usuario`: Nombre del usuario que realizó el análisis.
    """

    nombres_algoritmo = models.CharField(blank=True, max_length=50)  
    exactitud = models.FloatField(null=True)  
    nombre_usuario = models.CharField(blank=True, max_length=50)  

    def __str__(self):
        return f'|ID = [{self.id}]| NOMBRE = [{self.nombres_algoritmo}] ACC [{self.exactitud}]|'
# ------------------ MODELO Resultado_de_examenes ------------------
class Resultado_de_examenes(models.Model):
    """
    Modelo que almacena los resultados de exámenes clínicos.
    
    - `datos`: Archivo con los datos encriptados del examen.
    - `diagnostico`: Resultado del diagnóstico.
    - `fecha`: Fecha en la que se subió el examen.
    - `pacientes`: Relación con el modelo Pacientes (opcional).
    """

    datos = models.FileField(upload_to="datos-encriptados/")  # Archivo de datos encriptados
    diagnostico = models.CharField(max_length=50, blank=False)  
    fecha = models.DateTimeField(auto_now=True)  # Fecha de modificación automática
    pacientes = models.ForeignKey(Pacientes, null=True, blank=True, on_delete=models.CASCADE)

    def __str__(self):
        return f'|ID = [{self.id}]| DATOS = [{self.datos}]|'
# ------------------ MODELO Contacto ------------------
class Contacto(models.Model):
    """
    Modelo que almacena la información de contacto del paciente.
    
    - `direccion`: Dirección del paciente (opcional).
    - `telefono`: Número de teléfono del paciente (puede ser nulo).
    - `correo`: Dirección de correo electrónico.
    - `pacientes`: Relación uno a uno con el modelo Pacientes.
    """

    direccion = models.TextField(blank=True)  
    telefono = models.BigIntegerField(null=True)  # Número de teléfono con BigIntegerField
    correo = models.CharField(max_length=50)  
    pacientes = models.OneToOneField(Pacientes, null=True, blank=True, on_delete=models.CASCADE)

    def __str__(self):
        return f'|ID = [{self.id}]| DATOS = [{self.direccion}]|'
# ------------------ MODELO Consulta ------------------
class Consulta(models.Model):
    """
    Modelo que representa una consulta médica.
    
    - `motivo_de_consulta`: Razón de la consulta médica.
    - `diagnostico`: Diagnóstico proporcionado en la consulta.
    - `tratamiento`: Tratamiento indicado.
    - `sesiones`: Información sobre las sesiones de tratamiento.
    - `pacientes`: Relación con el modelo Pacientes.
    """

    motivo_de_consulta = models.TextField(blank=True)  
    dianostico = models.TextField(blank=True)  
    tratamiento = models.TextField(blank=True)  
    sesiones = models.TextField(blank=True)  

    pacientes = models.OneToOneField(Pacientes, null=True, blank=True, on_delete=models.CASCADE)

    def __str__(self):
        return f'|ID = [{self.id}]| Motivo de consulta = [{self.motivo_de_consulta}]|'
# ------------------ MODELO Antecedentes_clinicos ------------------
class Antecedentes_clinicos(models.Model):
    """
    Modelo que almacena los antecedentes clínicos del paciente.
    
    - `enfermedades`: Lista de enfermedades previas.
    - `medicamentos`: Medicamentos actuales.
    - `enfermedad`: Enfermedad actual.
    - `quirurgicos`: Antecedentes de cirugías previas.
    - `pacientes`: Relación uno a uno con el modelo Pacientes.
    """

    enfermedades = models.TextField(blank=True)  
    medicamentos = models.TextField(blank=True)  
    enfermedad = models.TextField(blank=True)  
    quirurgicos = models.TextField(blank=True)  

    pacientes = models.OneToOneField(Pacientes, null=True, blank=True, on_delete=models.CASCADE)

    def __str__(self):
        return f'|ID = [{self.id}]| Enfermedades = [{self.enfermedades}]|'
# ------------------ MODELO Datos ------------------
class Datos(models.Model):
    """
    Modelo que almacena información personal del paciente.
    
    - `fecha_de_nacimiento`: Fecha de nacimiento del paciente.
    - `edad`: Edad del paciente.
    - `genero`: Género del paciente (M/F/O).
    - `ocupacion_u_oficio`: Profesión u ocupación del paciente.
    - `pacientes`: Relación uno a uno con el modelo Pacientes.
    """

    fecha_de_nacimiento = models.DateField(blank=True)  
    edad = models.IntegerField(null=True)  
    genero = models.CharField(max_length=1)  # 'M', 'F' o 'O' para otro
    ocupacion_u_oficio = models.CharField(max_length=50)  

    pacientes = models.OneToOneField(Pacientes, null=True, blank=True, on_delete=models.CASCADE)

    def __str__(self):
        return f'|ID = [{self.id}]| Fecha de nacimiento = [{self.fecha_de_nacimiento}]|'
