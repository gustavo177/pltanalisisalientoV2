import matplotlib.pyplot as plt  # Biblioteca para visualización de gráficos
from io import BytesIO  # Permite manejar datos en memoria como archivos
import base64  # Utilizado para codificar imágenes en Base64
import numpy as np  # Biblioteca para cálculos numéricos y manejo de arrays
import pandas as pd  # Biblioteca para manejo y análisis de datos en estructuras tipo DataFrame
import seaborn as sns  # Biblioteca para visualización de datos basada en Matplotlib

# ------------------ Modelos de Machine Learning ------------------

# Regresión Logística
from sklearn.linear_model import LogisticRegression  # Importa el clasificador de Regresión Logística

# K-Nearest Neighbors (KNN)
from sklearn.neighbors import KNeighborsClassifier  # Importa el clasificador KNN

# Importa el modelo SVM
from sklearn.svm import SVC

# Importa el modelo DecisionTreeClassifier
from sklearn.tree import DecisionTreeClassifier

# Importa el modelo RandomForestClassifier
from sklearn.ensemble import RandomForestClassifier

# Importa el modelo GaussianNB de Naive Bayes
from sklearn.naive_bayes import GaussianNB

# Importa el modelo GradientBoostingClassifier
from sklearn.ensemble import GradientBoostingClassifier

# Importa el modelo SGDClassifier
from sklearn.linear_model import SGDClassifier

# Importa el modelo AdaBoostClassifier
from sklearn.ensemble import AdaBoostClassifier

# Importa el modelo XGBClassifier de XGBoost
from xgboost import XGBClassifier

# Importa el modelo CatBoostClassifier de CatBoost
from catboost import CatBoostClassifier

# **Validación Cruzada LOOCV**
from sklearn.model_selection import cross_val_score, LeaveOneOut

# Importa el modelo KMeans de scikit-learn
from sklearn.cluster import KMeans

# ------------------ Métricas de Evaluación ------------------

from sklearn.metrics import confusion_matrix, classification_report  # Matriz de confusión y reporte de clasificación
from sklearn.metrics import accuracy_score  # Métrica para calcular la exactitud del modelo
from sklearn.metrics import roc_curve, roc_auc_score  # ROC y AUC para evaluación de modelos
from sklearn.metrics import RocCurveDisplay  # Herramienta para visualizar curvas ROC

# ------------------ Módulos adicionales ------------------

import string  # Biblioteca para manejar cadenas de texto y caracteres especiales
import random  # Biblioteca para generar valores aleatorios

from sklearn.model_selection import cross_val_score, LeaveOneOut
def get_image():
    """
    Convierte un gráfico de Matplotlib en una imagen codificada en Base64.

    Pasos:
    1. Crea un buffer en memoria utilizando `BytesIO` para almacenar la imagen.
    2. Guarda el gráfico actual de Matplotlib en el buffer en formato PNG.
    3. Mueve el cursor al inicio del buffer con `seek(0)`.
    4. Obtiene el contenido binario del buffer y lo codifica en Base64.
    5. Decodifica la imagen codificada en Base64 a una cadena UTF-8.
    6. Libera la memoria del buffer y devuelve la imagen en formato Base64.

    Returns:
        str: Representación en Base64 de la imagen generada con Matplotlib.
    """

    # Crea un buffer en memoria para almacenar la imagen
    buffer = BytesIO()
    
    # Guarda el gráfico actual de Matplotlib en el buffer en formato PNG
    plt.savefig(buffer, format='png')
    
    # Mueve el cursor al inicio del buffer para leer su contenido
    buffer.seek(0)
    
    # Obtiene los datos binarios de la imagen
    image_png = buffer.getvalue()

    # Codifica la imagen en formato Base64
    graph = base64.b64encode(image_png)
    
    # Decodifica el contenido en Base64 a una cadena de texto UTF-8
    graph = graph.decode('utf-8')

    # Libera la memoria del buffer
    buffer.close()

    return graph
def graficando(**kwargs):
    """
    Genera un gráfico de líneas a partir de un DataFrame, representando la variación de voltajes en sensores.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'data': DataFrame con los datos a graficar.

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Extrae el DataFrame desde `kwargs` (parámetro `data`).
    3. Realiza una copia del DataFrame y renombra sus columnas para mayor claridad.
    4. Define el eje X en función del número de muestras en los datos.
    5. Grafica múltiples líneas, cada una representando un sensor.
    6. Configura etiquetas en los ejes y la leyenda del gráfico.
    7. Guarda el gráfico en formato Base64 para ser utilizado en una interfaz web.

    Returns:
        str: Imagen codificada en Base64 generada a partir del gráfico.
    """

    import matplotlib.pyplot as plt
    import numpy as np

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene el DataFrame desde los argumentos
    data = kwargs.get('data')

    # Crea una copia del DataFrame para evitar modificar el original
    data2 = data.copy()
    
    # Renombra las columnas del DataFrame
    data2.columns = ['1', '2', '3', '4', '5', '6', '7', '8']

    # Define el eje X en función del número de muestras
    x_shape = data.shape[0]
    x = np.linspace(0, x_shape, x_shape)

    # Graficar los sensores con etiquetas específicas
    plt.plot(x, data2['1'], label='SP-3')
    plt.plot(x, data2['2'], label='MQ-3')
    plt.plot(x, data2['3'], label='TGS 822')
    plt.plot(x, data2['4'], label='MQ-138')
    plt.plot(x, data2['5'], label='MQ-137')
    plt.plot(x, data2['6'], label='TGS 813')
    plt.plot(x, data2['7'], label='TGS 800')
    plt.plot(x, data2['8'], label='MQ-135')

    # Configuración de etiquetas y leyenda
    plt.xlabel('Muestras (#)')  # Etiqueta del eje X
    plt.ylabel('Voltaje (V)')  # Etiqueta del eje Y
    plt.legend(loc='center right', bbox_to_anchor=(1.40, 0.5))  # Ubicación de la leyenda

    # Ajustar el diseño y generar la imagen en formato Base64
    plt.tight_layout()
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def graficando_sin_Unnamed(**kwargs):
    """
    Genera un gráfico de líneas a partir de un DataFrame, omitiendo columnas sin nombre ('Unnamed').
    
    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'data': DataFrame con los datos a graficar.

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Extrae el DataFrame desde `kwargs` (parámetro `data`).
    3. Realiza una copia del DataFrame y renombra sus columnas para mayor claridad.
    4. Define el eje X en función del número de muestras en los datos.
    5. Grafica múltiples líneas, cada una representando un sensor.
    6. Configura etiquetas en los ejes y la leyenda del gráfico.
    7. Guarda el gráfico en formato Base64 para ser utilizado en una interfaz web.

    Returns:
        str: Imagen codificada en Base64 generada a partir del gráfico.
    """

    import matplotlib.pyplot as plt
    import numpy as np

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene el DataFrame desde los argumentos
    data = kwargs.get('data')

    # Crea una copia del DataFrame para evitar modificar el original
    data2 = data.copy()
    
    # Renombra las columnas del DataFrame
    data2.columns = ['1', '2', '3', '4', '5', '6', '7', '8', 'diagnosis']

    # Define el eje X en función del número de muestras
    x_shape = data.shape[0]
    x = np.linspace(0, x_shape, x_shape)

    # Graficar los sensores con etiquetas específicas
    plt.plot(x, data2['1'], label='SP-3')
    plt.plot(x, data2['2'], label='MQ-3')
    plt.plot(x, data2['3'], label='TGS 822')
    plt.plot(x, data2['4'], label='MQ-138')
    plt.plot(x, data2['5'], label='MQ-137')
    plt.plot(x, data2['6'], label='TGS 813')
    plt.plot(x, data2['7'], label='TGS 800')
    plt.plot(x, data2['8'], label='MQ-135')

    # Configuración de etiquetas y leyenda
    plt.xlabel('Muestras (#)')  # Etiqueta del eje X
    plt.ylabel('Voltaje (V)')  # Etiqueta del eje Y
    plt.legend(loc='center right', bbox_to_anchor=(1.40, 0.5))  # Ubicación de la leyenda

    # Mostrar el gráfico en pantalla (opcional, útil para pruebas)
    plt.show()

    # Ajustar el diseño y generar la imagen en formato Base64
    plt.tight_layout()
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def correlacion_pearson(**kwargs):
    """
    Genera un mapa de calor (heatmap) de la correlación de Pearson entre las variables de un DataFrame.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'data': DataFrame con los datos a analizar.

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Extrae el DataFrame desde `kwargs` (parámetro `data`).
    3. Realiza una copia del DataFrame para evitar modificar el original.
    4. Calcula la matriz de correlación de Pearson y genera un mapa de calor con Seaborn.
    5. Ajusta el diseño del gráfico y lo muestra.
    6. Convierte el gráfico en una imagen codificada en Base64 para su uso en una interfaz web.

    Returns:
        str: Imagen codificada en Base64 del mapa de calor de correlaciones.
    """

    # import matplotlib.pyplot as plt
    # import seaborn as sns

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene el DataFrame desde los argumentos
    data = kwargs.get('data')

    # Crea una copia del DataFrame para evitar modificar el original
    data2 = data.copy()

    # Configuración del tamaño del gráfico
    plt.figure(figsize=(20, 10))

    # Genera un heatmap con la correlación de Pearson entre las variables
    heatmap = sns.heatmap(data2.corr(), cmap="BrBG", annot=True)

    # Configura el título del heatmap
    heatmap.set_title(' ', fontdict={'fontsize': 25}, pad=11)

    # Ajusta la distribución del gráfico para evitar superposiciones
    plt.tight_layout()
    
    # Muestra el gráfico (opcional, útil en pruebas locales)
    plt.show()

    # Convierte el gráfico a formato Base64
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def graficando_una_senal(**kwargs):
    """
    Genera un gráfico de línea para un único sensor a partir de un DataFrame.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'data': DataFrame con los datos a graficar.
            - 'num_sensor': Clave del sensor a graficar (ejemplo: '1', '2', etc.).

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Extrae el DataFrame y el número del sensor desde `kwargs`.
    3. Realiza una copia del DataFrame y renombra sus columnas.
    4. Define el eje X en función del número de muestras en los datos.
    5. Grafica la señal correspondiente al sensor seleccionado.
    6. Configura etiquetas en los ejes del gráfico.
    7. Guarda el gráfico en formato Base64 para ser utilizado en una interfaz web.

    Returns:
        str: Imagen codificada en Base64 del gráfico de la señal.
    """

    import matplotlib.pyplot as plt
    import numpy as np

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene el DataFrame y el número del sensor desde los argumentos
    data = kwargs.get('data')
    num_sensor = kwargs.get('num_sensor')  # Debe ser una cadena ('1', '2', etc.)

    # Crea una copia del DataFrame para evitar modificar el original
    data2 = data.copy()
    
    # Renombra las columnas del DataFrame (asumiendo que hay 8 sensores)
    data2.columns = ['1', '2', '3', '4', '5', '6', '7', '8']

    # Define el eje X en función del número de muestras
    x_shape = data.shape[0]
    x = np.linspace(0, x_shape, x_shape)

    # Grafica la señal del sensor seleccionado
    plt.plot(x, data2[num_sensor])  # Se usa el índice del sensor

    # Configuración de etiquetas de los ejes
    plt.xlabel('Muestras (#)')  # Etiqueta del eje X
    plt.ylabel('Voltaje (V)')  # Etiqueta del eje Y

    # Mostrar el gráfico (opcional, útil en pruebas locales)
    plt.show()

    # Ajustar el diseño y generar la imagen en formato Base64
    plt.tight_layout()
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64

def graficando_una_senal_sin_Unnamed(**kwargs):
    """
    Genera un gráfico de línea para un único sensor a partir de un DataFrame, 
    omitiendo columnas sin nombre ('Unnamed').

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'data': DataFrame con los datos a graficar.
            - 'num_sensor': Clave del sensor a graficar (ejemplo: '1', '2', etc.).

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Extrae el DataFrame y el número del sensor desde `kwargs`.
    3. Realiza una copia del DataFrame y renombra sus columnas.
    4. Define el eje X en función del número de muestras en los datos.
    5. Grafica la señal correspondiente al sensor seleccionado.
    6. Configura etiquetas en los ejes del gráfico.
    7. Muestra el gráfico y ajusta el diseño.
    8. Guarda el gráfico en formato Base64 para ser utilizado en una interfaz web.

    Returns:
        str: Imagen codificada en Base64 del gráfico de la señal.
    """

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene el DataFrame y el número del sensor desde los argumentos
    data = kwargs.get('data')
    num_sensor = kwargs.get('num_sensor')

    # Crea una copia del DataFrame para evitar modificar el original
    data2 = data.copy()
    
    # Renombra las columnas del DataFrame
    data2.columns = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13']

    # Define el eje X en función del número de muestras
    x_shape = data.shape[0]
    x = np.linspace(0, x_shape, x_shape)

    # Grafica la señal del sensor seleccionado
    plt.plot(x, data2[num_sensor])
    
    # Configuración de etiquetas de los ejes
    plt.xlabel('Muestras (#)')  # Etiqueta del eje X
    plt.ylabel('Voltaje (V)')  # Etiqueta del eje Y

    # Muestra el gráfico
    plt.show()

    # Ajusta el diseño del gráfico
    plt.tight_layout()

    # Convierte el gráfico a formato Base64
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def congtar_digitos_letras(cadena):
    """
    Cuenta la cantidad de dígitos y letras en una cadena de texto.

    Parámetros:
        cadena (str): Cadena de texto a analizar.

    Proceso:
    1. Inicializa los contadores `digistos` y `letras` en 0.
    2. Obtiene la longitud total de la cadena.
    3. Itera sobre cada carácter de la cadena:
       - Si el carácter es un dígito (`isdigit()`), incrementa `digistos`.
       - Si el carácter es una letra (`isalpha()`), incrementa `letras`.
       - Los demás caracteres (espacios, signos, etc.) son ignorados.
    4. Retorna una tupla con la cantidad de dígitos, letras y el tamaño total de la cadena.

    Returns:
        tuple: (cantidad de dígitos, cantidad de letras, tamaño total de la cadena).
    """

    digistos = 0  # Contador de dígitos en la cadena
    letras = 0  # Contador de letras en la cadena
    tamanio = len(cadena)  # Longitud total de la cadena

    for i in cadena:
        if i.isdigit():
            digistos += 1  # Incrementa el contador de dígitos
        elif i.isalpha():
            letras += 1  # Incrementa el contador de letras
        else:
            pass  # Ignora otros caracteres (espacios, símbolos, etc.)

    return digistos, letras, tamanio  # Retorna los resultados
#---------------------------------------------------------------------------------
#---------------------CONVERTIR FieldFile A DAFAFRAME-----------------------------
#---------------------------------------------------------------------------------

def convertir_fieldfile_a_dataframe(**kwargs):
    """
    Convierte una lista de archivos CSV en una lista de DataFrames de Pandas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'lista': Lista de rutas de archivos CSV a leer.

    Proceso:
    1. Obtiene la lista de archivos CSV desde `kwargs`.
    2. Determina el tamaño de la lista (`tamanio`).
    3. Inicializa una lista vacía `almacenar_dataframe` para almacenar los DataFrames.
    4. Itera sobre cada archivo en la lista:
       - Carga el archivo CSV en un DataFrame con `pd.read_csv()`.
       - (Opcional) Se puede eliminar la columna `Unnamed: 0` si existe.
       - Agrega el DataFrame a la lista `almacenar_dataframe`.
    5. Retorna la lista de DataFrames.

    Returns:
        list: Lista de DataFrames generados a partir de los archivos CSV.
    """

    # Obtiene la lista de archivos desde los argumentos
    lista = kwargs.get('lista')
    tamanio = len(lista)  # Número de archivos en la lista
    almacenar_dataframe = []  # Lista para almacenar los DataFrames

    i = 0
    while i < tamanio:
        # Carga el archivo CSV en un DataFrame
        df = pd.read_csv(lista[i])

        # (Opcional) Se puede eliminar la columna 'Unnamed: 0' si existe
        # df = df.drop(['Unnamed: 0'], axis=1)

        # Agrega el DataFrame a la lista
        almacenar_dataframe.append(df)

        # Incrementa el contador
        i += 1

    return almacenar_dataframe  # Devuelve la lista de DataFrames
#-----------------------------------------------------------------------
#---------------------APLICANDO GMIN - GMAX-----------------------------
#-----------------------------------------------------------------------
def gmin_gmax(**kwargs):
    """
    Calcula la diferencia entre el máximo y el mínimo de cada columna en una lista de valores (Gmax - Gmin),
    y estructura los datos en un DataFrame con una columna adicional que representa el grupo al que pertenecen.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'lista': Matriz o lista de valores numéricos a procesar.
            - 'grupo': Identificador del grupo al que pertenecen los datos.

    Proceso:
    1. Obtiene la matriz de datos y el grupo desde `kwargs`.
    2. Calcula el máximo (`Gmax`) y el mínimo (`Gmin`) de cada columna.
    3. Calcula la diferencia `GA1 = Gmax - Gmin`.
    4. Convierte `GA1` a lista y le añade el identificador del grupo cada 8 elementos.
    5. Convierte la lista modificada a un array de NumPy.
    6. Reestructura los datos en una matriz con 9 columnas (8 características + grupo).
    7. Convierte la matriz resultante en un DataFrame de Pandas.
    8. Retorna el DataFrame generado.

    Returns:
        pd.DataFrame: DataFrame con las características calculadas y la columna del grupo.
    """

    # Obtiene los datos y el grupo desde los argumentos
    lista = kwargs.get('lista')
    grupo = kwargs.get('grupo')

    # Calcula el máximo y mínimo de cada columna
    Gmax = lista.max(axis=0)
    Gmin = lista.min(axis=0)

    # Calcula la diferencia entre valores máximos y mínimos
    GA1 = Gmax - Gmin

    # Convierte la diferencia en una lista
    GA1 = GA1.tolist()

    # Variables auxiliares para estructurar los datos
    i = 1
    i_div = 0
    almacenar_l = []

    # Recorre la lista de diferencias y añade el identificador de grupo cada 8 elementos
    for item in GA1:
        almacenar_l.append(item)
        if (i % 8) == 0:
            almacenar_l.append(grupo)  # Inserta el identificador del grupo
            i_div += 1  # Contador de filas en la nueva estructura
        i += 1

    # Convierte la lista a un array de NumPy
    GA1 = np.array(almacenar_l)
    GA11 = GA1.copy()

    # Reestructura la matriz para incluir la columna del grupo
    a = GA11.reshape((i_div, 9))  # 8 características + 1 columna de grupo

    # Convierte la matriz en un DataFrame de Pandas
    df1 = pd.DataFrame(a)

    return df1  # Retorna el DataFrame generado
#-----------------------------------------------------------------------
#---------------------APLICANDO Gf - Gi---------------------------------
#-----------------------------------------------------------------------
def gf_gi(**kwargs):
    """
    Calcula la diferencia entre la primera y la última fila de una lista de valores (Gf - Gi),
    y estructura los datos en un DataFrame con una columna adicional que representa el grupo al que pertenecen.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'lista': Matriz o lista de valores numéricos a procesar.
            - 'grupo': Identificador del grupo al que pertenecen los datos.

    Proceso:
    1. Obtiene la matriz de datos y el grupo desde `kwargs`.
    2. Determina el índice de la última fila de la matriz (`d_final`).
    3. Extrae la primera fila (`Gi`) y la última fila (`Gf`) de la matriz.
    4. Calcula la diferencia `GA1 = Gf - Gi`.
    5. Convierte `GA1` a lista y le añade el identificador del grupo cada 8 elementos.
    6. Convierte la lista modificada a un array de NumPy.
    7. Reestructura los datos en una matriz con 9 columnas (8 características + grupo).
    8. Convierte la matriz resultante en un DataFrame de Pandas.
    9. Retorna el DataFrame generado.

    Returns:
        pd.DataFrame: DataFrame con las características calculadas y la columna del grupo.
    """

    # Obtiene los datos y el grupo desde los argumentos
    lista = kwargs.get('lista')
    grupo = kwargs.get('grupo')

    # Determina el índice de la última fila en la matriz
    d_final = (int(lista.shape[0])) - 1

    # Extrae la primera fila (Gi) y la última fila (Gf) de la matriz
    Gi = lista[0]
    Gf = lista[d_final]

    # Calcula la diferencia entre la última y la primera fila
    GA1 = Gf - Gi

    # Convierte la diferencia en una lista
    GA1 = GA1.tolist()

    # Variables auxiliares para estructurar los datos
    i = 1
    i_div = 0
    almacenar_l = []

    # Recorre la lista de diferencias y añade el identificador de grupo cada 8 elementos
    for item in GA1:
        almacenar_l.append(item)
        if (i % 8) == 0:
            almacenar_l.append(grupo)  # Inserta el identificador del grupo
            i_div += 1  # Contador de filas en la nueva estructura
        i += 1

    # Convierte la lista a un array de NumPy
    GA1 = np.array(almacenar_l)
    GA11 = GA1.copy()

    # Reestructura la matriz para incluir la columna del grupo
    a = GA11.reshape((i_div, 9))  # 8 características + 1 columna de grupo

    # Convierte la matriz en un DataFrame de Pandas
    df1 = pd.DataFrame(a)

    return df1  # Retorna el DataFrame generado
#-----------------------------------------------------------------------
#---- APLICANDO TODOS LOS MODELOS QUE SE VAN A TENER EN CUENTA----------
#-----------------------------------------------------------------------
def graficando_diagnosis(**kwargs):
    """
    Genera un diagrama de barras que muestra la distribución de la variable 'diagnosis' en un DataFrame.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'data': DataFrame con los datos a graficar.

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Obtiene el DataFrame desde `kwargs`.
    3. Configura el tamaño del gráfico (4x2 pulgadas).
    4. Genera un gráfico de barras con Seaborn para visualizar la variable 'diagnosis'.
    5. Agrega un título al gráfico.
    6. Muestra el gráfico (opcional en entornos de desarrollo).
    7. Ajusta el diseño del gráfico para evitar superposiciones.
    8. Convierte el gráfico en una imagen codificada en Base64.
    9. Retorna la imagen codificada en Base64.

    Returns:
        str: Imagen codificada en Base64 del diagrama de barras.
    """

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene el DataFrame desde los argumentos
    df = kwargs.get('data')

    # Configuración del tamaño del gráfico
    plt.figure(figsize=(4, 2))

    # Genera un diagrama de barras para la variable 'diagnosis'
    sns.countplot(x="diagnosis", data=df, palette='magma')

    # Agrega un título al gráfico
    plt.title("Diagrama de barras")

    # Muestra el gráfico (opcional, útil en pruebas locales)
    plt.show()

    # Ajusta el diseño del gráfico para evitar superposiciones
    plt.tight_layout()

    # Convierte el gráfico a formato Base64
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def graficando_pca(**kwargs):
    """
    Genera un gráfico de dispersión de los dos primeros componentes principales de un Análisis de Componentes Principales (PCA).

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'df': DataFrame original con la variable 'diagnosis'.
            - 'data': DataFrame con los resultados del PCA, incluyendo los componentes principales.
            - 'lista_t': Lista de valores únicos de la variable 'diagnosis' (clases objetivo).

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Obtiene los DataFrames y la lista de clases objetivo desde `kwargs`.
    3. Configura el tamaño del gráfico y los estilos de los ejes.
    4. Itera sobre cada categoría en `targets` para trazar los puntos correspondientes en el gráfico de dispersión.
    5. Filtra los datos de PCA según la categoría en `diagnosis`.
    6. Representa los datos con `plt.scatter()`, visualizando cada categoría por separado.
    7. Agrega etiquetas a los ejes y un título.
    8. Agrega la leyenda del gráfico.
    9. Muestra el gráfico y ajusta su diseño.
    10. Convierte el gráfico en una imagen codificada en Base64 y la retorna.

    Returns:
        str: Imagen codificada en Base64 del gráfico PCA.
    """

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene los datos desde los argumentos
    df = kwargs.get('df')  # DataFrame original con la variable 'diagnosis'
    pca_df = kwargs.get('data')  # DataFrame con los resultados de PCA
    targets = kwargs.get('lista_t')  # Lista de categorías en 'diagnosis'

    # Configuración del gráfico
    plt.figure(figsize=(16, 8))
    plt.xticks(fontsize=12)
    plt.yticks(fontsize=14)
    plt.xlabel('Componente Principal - 1', fontsize=20)
    plt.ylabel('Componente Principal - 2', fontsize=20)
    plt.title("Análisis de Componentes Principales (PCA)", fontsize=20)

    # Itera sobre cada categoría en 'targets' y grafica sus puntos
    for target in zip(targets):
        # Filtra los datos según la categoría en 'diagnosis'
        indicesTokeep = df['diagnosis'] == target

        # Gráfico de dispersión de los dos primeros componentes principales
        plt.scatter(pca_df.loc[indicesTokeep, 'principal component 1'],
                    pca_df.loc[indicesTokeep, 'principal component 2'], s=50)

    # Agrega la leyenda con los nombres de las clases objetivo
    plt.legend(targets, prop={'size': 15})

    # Muestra el gráfico (opcional, útil en pruebas locales)
    plt.show()

    # Ajusta el diseño del gráfico para evitar superposiciones
    plt.tight_layout()

    # Convierte el gráfico a formato Base64
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def graficando_ica(**kwargs):
    """
    Genera un gráfico de dispersión de los dos primeros componentes de un Análisis de Componentes Independientes (ICA).

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'df': DataFrame original con la variable 'diagnosis'.
            - 'data': DataFrame con los resultados del ICA, incluyendo los componentes independientes.
            - 'lista_t': Lista de valores únicos de la variable 'diagnosis' (clases objetivo).

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Obtiene los DataFrames y la lista de clases objetivo desde `kwargs`.
    3. Configura el tamaño del gráfico y los estilos de los ejes.
    4. Itera sobre cada categoría en `targets` para trazar los puntos correspondientes en el gráfico de dispersión.
    5. Filtra los datos de ICA según la categoría en `diagnosis`.
    6. Representa los datos con `plt.scatter()`, visualizando cada categoría por separado.
    7. Agrega etiquetas a los ejes y un título.
    8. Agrega la leyenda del gráfico.
    9. Muestra el gráfico y ajusta su diseño.
    10. Convierte el gráfico en una imagen codificada en Base64 y la retorna.

    Returns:
        str: Imagen codificada en Base64 del gráfico ICA.
    """

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene los datos desde los argumentos
    df = kwargs.get('df')  # DataFrame original con la variable 'diagnosis'
    pca_df = kwargs.get('data')  # DataFrame con los valores transformados por ICA
    targets = kwargs.get('lista_t')  # Lista de categorías en 'diagnosis'

    # Configuración del gráfico
    plt.figure(figsize=(16, 8))
    plt.xticks(fontsize=12)
    plt.yticks(fontsize=14)
    plt.xlabel('Componente Independiente - 1', fontsize=20)
    plt.ylabel('Componente Independiente - 2', fontsize=20)
    plt.title("Análisis de Componentes Independientes (ICA)", fontsize=20)

    # Itera sobre cada categoría en 'targets' y grafica sus puntos
    for target in zip(targets):
        # Filtra los datos según la categoría en 'diagnosis'
        indicesTokeep = df['diagnosis'] == target

        # Gráfico de dispersión de los dos primeros componentes independientes
        plt.scatter(pca_df.loc[indicesTokeep, 'principal component 1'],
                    pca_df.loc[indicesTokeep, 'principal component 2'], s=50)

    # Agrega la leyenda con los nombres de las clases objetivo
    plt.legend(targets, prop={'size': 15})

    # Muestra el gráfico (opcional, útil en pruebas locales)
    plt.show()

    # Ajusta el diseño del gráfico para evitar superposiciones
    plt.tight_layout()

    # Convierte el gráfico a formato Base64
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def graficando_fa(**kwargs):
    """
    Genera un gráfico de dispersión de los dos primeros componentes de un Análisis de Factores (FA).

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'df': DataFrame original con la variable 'diagnosis'.
            - 'data': DataFrame con los resultados del FA, incluyendo los factores extraídos.
            - 'lista_t': Lista de valores únicos de la variable 'diagnosis' (clases objetivo).

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Obtiene los DataFrames y la lista de clases objetivo desde `kwargs`.
    3. Configura el tamaño del gráfico y los estilos de los ejes.
    4. Itera sobre cada categoría en `targets` para trazar los puntos correspondientes en el gráfico de dispersión.
    5. Filtra los datos de FA según la categoría en `diagnosis`.
    6. Representa los datos con `plt.scatter()`, visualizando cada categoría por separado.
    7. Agrega etiquetas a los ejes y un título.
    8. Agrega la leyenda del gráfico.
    9. Muestra el gráfico y ajusta su diseño.
    10. Convierte el gráfico en una imagen codificada en Base64 y la retorna.

    Returns:
        str: Imagen codificada en Base64 del gráfico FA.
    """

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene los datos desde los argumentos
    df = kwargs.get('df')  # DataFrame original con la variable 'diagnosis'
    pca_df = kwargs.get('data')  # DataFrame con los valores transformados por FA
    targets = kwargs.get('lista_t')  # Lista de categorías en 'diagnosis'

    # Configuración del gráfico
    plt.figure(figsize=(16, 8))
    plt.xticks(fontsize=12)
    plt.yticks(fontsize=14)
    plt.xlabel('Componente Principal - 1', fontsize=20)
    plt.ylabel('Componente Principal - 2', fontsize=20)
    plt.title("Análisis de Factores (FA)", fontsize=20)

    # Itera sobre cada categoría en 'targets' y grafica sus puntos
    for target in zip(targets):
        # Filtra los datos según la categoría en 'diagnosis'
        indicesTokeep = df['diagnosis'] == target

        # Gráfico de dispersión de los dos primeros factores extraídos
        plt.scatter(pca_df.loc[indicesTokeep, 'principal component 1'],
                    pca_df.loc[indicesTokeep, 'principal component 2'], s=50)

    # Agrega la leyenda con los nombres de las clases objetivo
    plt.legend(targets, prop={'size': 15})

    # Muestra el gráfico (opcional, útil en pruebas locales)
    plt.show()

    # Ajusta el diseño del gráfico para evitar superposiciones
    plt.tight_layout()

    # Convierte el gráfico a formato Base64
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def graficando_lda(**kwargs):
    """
    Genera un gráfico de dispersión de los dos primeros componentes del Análisis Discriminante Lineal (LDA).

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'df': DataFrame original con la variable 'diagnosis'.
            - 'data': DataFrame con los resultados del LDA, incluyendo los componentes discriminantes.
            - 'lista_t': Lista de valores únicos de la variable 'diagnosis' (clases objetivo).

    Proceso:
    1. Activa un backend no interactivo para Matplotlib (`AGG`).
    2. Obtiene los DataFrames y la lista de clases objetivo desde `kwargs`.
    3. Configura el tamaño del gráfico y los estilos de los ejes.
    4. Itera sobre cada categoría en `targets` para trazar los puntos correspondientes en el gráfico de dispersión.
    5. Filtra los datos de LDA según la categoría en `diagnosis`.
    6. Representa los datos con `plt.scatter()`, visualizando cada categoría por separado.
    7. Agrega etiquetas a los ejes y un título.
    8. Agrega la leyenda del gráfico.
    9. Muestra el gráfico y ajusta su diseño.
    10. Convierte el gráfico en una imagen codificada en Base64 y la retorna.

    Returns:
        str: Imagen codificada en Base64 del gráfico LDA.
    """

    plt.switch_backend('AGG')  # Cambia el backend para evitar mostrar gráficos en ventanas emergentes

    # Obtiene los datos desde los argumentos
    df = kwargs.get('df')  # DataFrame original con la variable 'diagnosis'
    pca_df = kwargs.get('data')  # DataFrame con los valores transformados por LDA
    targets = kwargs.get('lista_t')  # Lista de categorías en 'diagnosis'

    # Configuración del gráfico
    plt.figure(figsize=(16, 8))
    plt.xticks(fontsize=12)
    plt.yticks(fontsize=14)
    plt.xlabel('Componente Principal - 1', fontsize=20)
    plt.ylabel('Componente Principal - 2', fontsize=20)
    plt.title("Análisis Discriminante Lineal (LDA)", fontsize=20)

    # Itera sobre cada categoría en 'targets' y grafica sus puntos
    for target in zip(targets):
        # Filtra los datos según la categoría en 'diagnosis'
        indicesTokeep = df['diagnosis'] == target

        # Gráfico de dispersión de los dos primeros componentes discriminantes
        plt.scatter(pca_df.loc[indicesTokeep, 'principal component 1'],
                    pca_df.loc[indicesTokeep, 'principal component 2'], s=50)

    # Agrega la leyenda con los nombres de las clases objetivo
    plt.legend(targets, prop={'size': 15})

    # Muestra el gráfico (opcional, útil en pruebas locales)
    plt.show()

    # Ajusta el diseño del gráfico para evitar superposiciones
    plt.tight_layout()

    # Convierte el gráfico a formato Base64
    graph = get_image()

    return graph  # Devuelve la imagen codificada en Base64
def convertir_classification_report_dataframe(reporte_str):
    """
    Convierte un reporte de clasificación de `classification_report` de Scikit-Learn en un DataFrame de Pandas.

    Parámetros:
        reporte_str (str): Reporte de clasificación en formato de cadena de texto (string),
                           generado por `classification_report()` de Scikit-Learn.

    Proceso:
    1. Divide el reporte en líneas y luego en palabras, eliminando espacios adicionales.
    2. Extrae los nombres de las columnas desde la primera línea del reporte.
    3. Procesa cada fila del reporte y almacena los valores en una lista.
    4. Verifica si hay nombres de filas con múltiples palabras (`avg / total`) y las une correctamente.
    5. Ajusta el número de columnas para asegurarse de que todas las filas tengan el mismo tamaño.
    6. Convierte la lista de valores en un DataFrame de Pandas.
    7. Retorna el DataFrame con el reporte estructurado.

    Returns:
        pd.DataFrame: DataFrame con el reporte de clasificación formateado en columnas.
    """

    # Divide la cadena del reporte en líneas y luego cada línea en palabras
    dividir_cadena = [x.split(' ') for x in reporte_str.split('\n')]

    # Extrae los nombres de las columnas desde la primera línea del reporte
    nombres_columnas = [''] + [x for x in dividir_cadena[0] if x != '']

    values = []  # Lista para almacenar los valores del reporte

    # Itera sobre las filas del reporte, omitiendo la primera y última línea vacía
    for fila_de_la_tabla in dividir_cadena[1:-1]:
        # Filtra espacios en blanco en la fila
        fila_de_la_tabla = [value for value in fila_de_la_tabla if value != '']
        
        # Si la fila no está vacía, se agrega a la lista de valores
        if fila_de_la_tabla != []:
            values.append(fila_de_la_tabla)

    # Ajuste de nombres y estructura de las filas
    for i in values:
        for j in range(len(i)):
            # Une nombres de filas con más de una palabra (ejemplo: 'avg / total')
            if i[1] == 'avg':
                i[0:2] = [' '.join(i[0:2])]

            # Si la fila solo tiene 3 valores, se rellenan con NaN en las posiciones faltantes
            if len(i) == 3:
                i.insert(1, np.nan)  # Columna precision
                i.insert(2, np.nan)  # Columna recall

    # Convierte la lista en un DataFrame de Pandas
    report_to_df = pd.DataFrame(data=values, columns=nombres_columnas)

    return report_to_df  # Retorna el DataFrame con el reporte formateado
def logisic_regression(**kwargs):
    """
    Implementa un modelo de Regresión Logística con opciones de penalización y solver,
    y realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.
            - 'penalty_op': Tipo de penalización a usar en la regresión logística.
            - 'solver_op': Algoritmo de optimización a utilizar.
            
    Proceso:
    1. Inicializa y entrena un modelo de Regresión Logística con los hiperparámetros especificados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Obtiene los hiperparámetros
    penalty_opcion = kwargs.get('penalty_op')
    solver_opcion = kwargs.get('solver_op')

    # Inicializa el modelo de Regresión Logística
    LR = LogisticRegression(penalty=penalty_opcion, solver=solver_opcion)

    # Entrenamos el modelo con los datos de entrenamiento
    LR.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_LR = LR.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(LR, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_LR), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_LR)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_LR)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_LR)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)
def knn(**kwargs):
    """
    Implementa un modelo de K-Nearest Neighbors (KNN) con opciones de configuración,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.
            - 'n_neighbors_op': Número de vecinos a considerar en el modelo.
            - 'weights_op': Peso de los vecinos ('uniform', 'distance').
            - 'algorithm_op': Algoritmo usado para encontrar los vecinos más cercanos.

    Proceso:
    1. Inicializa y entrena un modelo de KNN con los hiperparámetros especificados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Obtiene los hiperparámetros
    n_neighbors_opcion = kwargs.get('n_neighbors_op')
    weights_opcion = kwargs.get('weights_op')
    algorithm_opcion = kwargs.get('algorithm_op')

    # Inicializa el modelo de KNN
    knn = KNeighborsClassifier(n_neighbors=n_neighbors_opcion, weights=weights_opcion, algorithm=algorithm_opcion)

    # Entrenamos el modelo con los datos de entrenamiento
    knn.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_knn = knn.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(knn, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_knn), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_knn)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_knn)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_knn)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)
def svc(**kwargs):
    """
    Implementa un modelo de Support Vector Classification (SVC) con opción de configuración del kernel,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.
            - 'kernel_op': Tipo de kernel a utilizar en la SVM ('linear', 'poly', 'rbf', 'sigmoid').

    Proceso:
    1. Inicializa y entrena un modelo de SVM con el kernel especificado.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Obtiene la opción del kernel
    kernel_opcion = kwargs.get('kernel_op')

    # Inicializa el modelo de SVC con el kernel especificado
    svc = SVC(kernel=kernel_opcion)

    # Entrenamos el modelo con los datos de entrenamiento
    svc.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_svc = svc.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(svc, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_svc), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_svc)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_svc)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_svc)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)

def tree(**kwargs):
    """
    Implementa un modelo de Decision Tree Classifier con opciones de configuración,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.
            - 'max_features_op': Número máximo de características a considerar en la división.
            - 'criterion_op': Criterio de selección de la mejor división ('gini', 'entropy').

    Proceso:
    1. Inicializa y entrena un modelo de Árbol de Decisión con los hiperparámetros especificados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Obtiene los hiperparámetros del modelo
    max_features_opcion = kwargs.get('max_features_op')
    criterion_opcion = kwargs.get('criterion_op')

    # Inicializa el modelo de Árbol de Decisión con los hiperparámetros especificados
    dtc = DecisionTreeClassifier(max_features=max_features_opcion, criterion=criterion_opcion)

    # Entrenamos el modelo con los datos de entrenamiento
    dtc.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_dtc = dtc.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(dtc, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_dtc), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_dtc)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_dtc)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_dtc)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)

def randomForest(**kwargs):
    """
    Implementa un modelo de Random Forest Classifier con opciones de configuración,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.
            - 'max_features_op': Número máximo de características a considerar en cada división.
            - 'criterion_op': Criterio de selección de la mejor división ('gini', 'entropy').

    Proceso:
    1. Inicializa y entrena un modelo de Random Forest con los hiperparámetros especificados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Obtiene los hiperparámetros del modelo
    max_features_opcion = kwargs.get('max_features_op')
    criterion_opcion = kwargs.get('criterion_op')

    # Inicializa el modelo de Random Forest con los hiperparámetros especificados
    dtc = RandomForestClassifier(max_features=max_features_opcion, criterion=criterion_opcion)

    # Entrenamos el modelo con los datos de entrenamiento
    dtc.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_dtc = dtc.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(dtc, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_dtc), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_dtc)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_dtc)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_dtc)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)

def naiveBayes(**kwargs):
    """
    Implementa un modelo de Naive Bayes Gaussiano para clasificación,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.

    Proceso:
    1. Inicializa y entrena un modelo de Naive Bayes Gaussiano.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')
    
    # Inicializa el modelo de Naive Bayes Gaussiano
    gnb = GaussianNB()

    # Entrenamos el modelo con los datos de entrenamiento
    gnb.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_gnb = gnb.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(gnb, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_gnb), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_gnb)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_gnb)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_gnb)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)

def gradientBoosting(**kwargs):
    """
    Implementa un modelo de Gradient Boosting Classifier para clasificación,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.

    Proceso:
    1. Inicializa y entrena un modelo de Gradient Boosting Classifier.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')
    
    # Inicializa el modelo de Gradient Boosting
    gbc = GradientBoostingClassifier()

    # Entrenamos el modelo con los datos de entrenamiento
    gbc.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_gbc = gbc.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(gbc, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_gbc), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_gbc)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_gbc)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_gbc)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)

def stochasticGradientDecent(**kwargs):
    """
    Implementa un modelo de Stochastic Gradient Descent (SGD) Classifier para clasificación,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.
            - 'penalty_op': Tipo de regularización a usar ('l2', 'l1', 'elasticnet', 'none').
            - 'loss_op': Función de pérdida a utilizar ('hinge', 'log', 'modified_huber', etc.).

    Proceso:
    1. Inicializa y entrena un modelo de SGDClassifier con los hiperparámetros especificados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Obtiene los hiperparámetros del modelo
    penalty_opcion = kwargs.get('penalty_op')
    loss_opcion = kwargs.get('loss_op')

    # Inicializa el modelo SGDClassifier con los hiperparámetros especificados
    if penalty_opcion == 'none':
        sgdc = SGDClassifier(penalty=None, loss=loss_opcion)
    else:
        sgdc = SGDClassifier(penalty=penalty_opcion, loss=loss_opcion)

    # Entrenamos el modelo con los datos de entrenamiento
    sgdc.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_sgdc = sgdc.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(sgdc, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_sgdc), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_sgdc)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_sgdc)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_sgdc)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)
def adoBoost(**kwargs):
    """
    Implementa un modelo de AdaBoost Classifier para clasificación,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.
            - 'algorithm_op': Algoritmo de actualización de pesos ('SAMME' o 'SAMME.R').

    Proceso:
    1. Inicializa y entrena un modelo de AdaBoost Classifier con los hiperparámetros especificados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Obtiene los hiperparámetros del modelo
    algorithm_opcion = kwargs.get('algorithm_op')

    # Inicializa el modelo de AdaBoost con el algoritmo especificado ('SAMME' o 'SAMME.R')
    adb = AdaBoostClassifier(algorithm=algorithm_opcion)

    # Entrenamos el modelo con los datos de entrenamiento
    adb.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_adb = adb.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(adb, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_adb), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_adb)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_adb)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_adb)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)

def xgbBoost(**kwargs):
    """
    Implementa un modelo de XGBoost Classifier para clasificación,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.

    Proceso:
    1. Inicializa y entrena un modelo de XGBoost Classifier con los hiperparámetros predeterminados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Inicializa el modelo de XGBoost con los parámetros por defecto
    xgb = XGBClassifier()

    # Entrenamos el modelo con los datos de entrenamiento
    xgb.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_xgb = xgb.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(xgb, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_xgb), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_xgb)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_xgb)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_xgb)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)

def catBoost(**kwargs):
    """
    Implementa un modelo de CatBoost Classifier para clasificación,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.

    Proceso:
    1. Inicializa y entrena un modelo de CatBoost Classifier con los hiperparámetros predeterminados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')
   
    # Inicializa el modelo de CatBoost con los parámetros por defecto
    cb = CatBoostClassifier(verbose=0)  # Se desactiva la salida en consola para evitar spam

    # Entrenamos el modelo con los datos de entrenamiento
    cb.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_cb = cb.predict(X_test)
    
    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(cb, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_cb), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_cb)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_cb)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_cb)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)
def graficas_de_barras(**kwargs):
    """
    Genera un diagrama de barras para visualizar la exactitud de diferentes algoritmos.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'data': DataFrame con las columnas:
                - 'Nombres del algoritmo': Nombre del algoritmo utilizado.
                - 'Exactitud': Precisión obtenida por cada algoritmo.

    Proceso:
    1. Extrae los nombres de los algoritmos y sus respectivas precisiones del DataFrame.
    2. Crea un gráfico de barras donde el eje X representa los nombres de los algoritmos
       y el eje Y la exactitud obtenida.
    3. Rota las etiquetas del eje X para mejorar la visualización.
    4. Muestra la cuadrícula en el fondo del gráfico.
    5. Retorna la imagen generada como un string en formato base64.

    Returns:
        str: Imagen en formato base64 del diagrama de barras.
    """

    # Configura Matplotlib para no depender de un backend gráfico
    plt.switch_backend('AGG')

    # Obtiene el DataFrame con los datos
    df = kwargs.get('data')

    # Extrae los nombres de los algoritmos y sus valores de exactitud
    x = list(df['Nombres del algoritmo'])
    y = list(df['Exactitud'])

    # Crea la figura y los ejes para la gráfica
    fig, ax = plt.subplots()
    ax.bar(x, y)  # Crea el gráfico de barras

    # Rotar etiquetas del eje X para evitar solapamientos
    fig.autofmt_xdate(rotation=45)

    # Agregar cuadrícula para mejor interpretación
    plt.grid(True)

    # Título del gráfico
    plt.title("Diagrama de barras")

    # Mostrar la gráfica
    plt.show()

    # Ajustar el diseño para evitar superposiciones
    plt.tight_layout()

    # Convertir la imagen en base64
    graph = get_image()

    return graph

def kMeans(**kwargs):
    """
    Implementa un modelo de K-Means para clasificación no supervisada,
    realiza validación cruzada LOOCV, evaluación de métricas y generación de gráficas.

    Parámetros:
        **kwargs (dict): Argumentos clave que incluyen:
            - 'x_train': Conjunto de entrenamiento de características.
            - 'x_test': Conjunto de prueba de características.
            - 'y_train': Etiquetas de entrenamiento.
            - 'y_test': Etiquetas de prueba.
            - 'n_clusters_op': Número de clusters a generar.
            - 'init_op': Método de inicialización de los centroides ('k-means++', 'random').
            - 'algorithm_op': Algoritmo de optimización ('auto', 'full', 'elkan').

    Proceso:
    1. Inicializa y entrena un modelo de K-Means con los hiperparámetros especificados.
    2. Realiza predicciones en el conjunto de prueba.
    3. Calcula validación cruzada utilizando Leave-One-Out (LOOCV).
    4. Genera una matriz de confusión sin normalizar y otra normalizada.
    5. Calcula métricas de precisión (`accuracy_score`) y genera un reporte de clasificación.
    6. Retorna las imágenes de las matrices de confusión, la precisión del modelo,
       el reporte de clasificación y la validación cruzada LOOCV.

    Returns:
        tuple: (imagen matriz de confusión sin normalizar, imagen matriz de confusión normalizada,
                precisión del modelo, reporte de clasificación en formato DataFrame,
                promedio de validación cruzada LOOCV).
    """

    # Obtiene los conjuntos de datos desde los argumentos
    X_train = kwargs.get('x_train')
    X_test = kwargs.get('x_test')
    y_train = kwargs.get('y_train')
    y_test = kwargs.get('y_test')

    # Obtiene los hiperparámetros del modelo
    n_clusters_opcion = kwargs.get('n_clusters_op')
    init_opcion = kwargs.get('init_op')
    algorithm_opcion = kwargs.get('algorithm_op')

    # Inicializa el modelo K-Means con los parámetros especificados
    km = KMeans(n_clusters=n_clusters_opcion, init=init_opcion, algorithm=algorithm_opcion)

    # Entrenamos el modelo con los datos de entrenamiento
    km.fit(X_train, y_train)

    # Realizamos predicciones en el conjunto de prueba
    Y_km = km.predict(X_test)

    # **Validación Cruzada LOOCV**
    # from sklearn.model_selection import cross_val_score, LeaveOneOut

    leave_validation = LeaveOneOut()
    validacion_cruzada_promedio_LeaveOneOut = cross_val_score(km, X_train, y_train, cv=leave_validation).mean()

    # print(f"Validación cruzada (LOOCV) = {validacion_cruzada_promedio_LeaveOneOut}")

    # **Matriz de Confusión Sin Normalización**
    plt.switch_backend('AGG')
    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Sin Escala", fontsize=10)
    sns.heatmap(confusion_matrix(y_test, Y_km), annot=True, cmap='viridis', fmt='.0f', linewidths=0.5)
    plt.show()
    plt.tight_layout()
    graph = get_image()

    # **Matriz de Confusión Normalizada**
    cm = confusion_matrix(y_test, Y_km)
    cmn = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(5, 2))
    plt.title("Matriz de Confusión Con Escala", fontsize=10)
    sns.heatmap(cmn, annot=True, fmt='.2f', linewidths=0.5)
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
    plt.tight_layout()
    graph2 = get_image()

    # **Cálculo de Precisión**
    precision = accuracy_score(y_test, Y_km)

    # **Generación del Reporte de Clasificación**
    tabla_precision = classification_report(y_test, Y_km)
    tabla_precision = convertir_classification_report_dataframe(tabla_precision)

    return (graph, graph2, precision, tabla_precision, validacion_cruzada_promedio_LeaveOneOut)
def aHsMinSeg(x):
    """
    Convierte una duración en segundos a una tupla con el formato (horas, minutos, segundos).

    Parámetros:
        x (int): Duración en segundos (debe ser un número entero).

    Proceso:
    1. Calcula las horas dividiendo `x` entre 3600.
    2. Calcula los minutos tomando el residuo de la división anterior y dividiéndolo entre 60.
    3. Calcula los segundos obteniendo el residuo de la división anterior.

    Returns:
        tuple: (horas, minutos, segundos) representando la duración en formato de tiempo.
    """

    hs = x // 3600  # Calcula el número de horas
    min = (x % 3600) // 60  # Calcula los minutos restantes después de extraer las horas
    seg = (x % 3600) % 60  # Calcula los segundos restantes

    return (hs, min, seg)
def palabras_aleatorias():
    """
    Genera una cadena de 8 caracteres aleatorios de letras del alfabeto en un orden específico.

    Proceso:
    1. Selecciona 8 letras aleatorias (mayúsculas o minúsculas) del alfabeto.
    2. Reorganiza las letras en un orden específico.
    3. Concatenar las letras en una palabra con un prefijo `_`.

    Returns:
        str: Palabra generada aleatoriamente con 8 caracteres, precedida por un guion bajo (`_`).
    """

    import random
    import string

    # Selecciona 8 letras aleatorias del alfabeto
    letra_1 = random.choice(string.ascii_letters)
    letra_2 = random.choice(string.ascii_letters)
    letra_3 = random.choice(string.ascii_letters)
    letra_4 = random.choice(string.ascii_letters)
    letra_5 = random.choice(string.ascii_letters)
    letra_6 = random.choice(string.ascii_letters)
    letra_7 = random.choice(string.ascii_letters)
    letra_8 = random.choice(string.ascii_letters)

    # Reorganiza las letras en un orden específico y las concatena en una palabra
    palabra = '_' + str(letra_1) + str(letra_4) + str(letra_2) + str(letra_3) + \
              str(letra_8) + str(letra_7) + str(letra_5) + str(letra_6)

    return palabra
