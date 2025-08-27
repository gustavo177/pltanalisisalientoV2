from django.urls import path  # Importa la función `path` para definir rutas en Django
from .import views  # Importa las vistas desde `views.py`

from django.conf import settings  
from django.conf.urls.static import static  # Permite servir archivos estáticos en modo desarrollo

urlpatterns = [ 
    # ------------------ Autenticación ------------------
    path('', views.home, name="home"),  # Página principal
    path('signup/', views.signup, name="signup"),  # Registro de usuario
    path('logout/', views.signout, name='logout'),  # Cierre de sesión
    path('signin/', views.signin, name='signin'),  # Inicio de sesión

    # ------------------ Gestión de datos ------------------
    path('datos-en-linea/', views.datosEnLinea, name="datos-en-linea"),  # Carga de datos en línea
    path('datos-en-linea-v2/', views.datosEnLineaV2, name="datos-en-linea-v2"),  # Segunda versión de carga en línea
    path('datos-local/', views.datosLocal, name="datos-local"),  # Carga de datos desde almacenamiento local
    path('lista-pacientes/', views.listarPacientes, name="lista-de-pacientes"),  # Listado de pacientes

    # ------------------ Selección de clasificador ------------------
    path('seleccion-de-clasificador/', views.seleccionClasificador, name="seleccion-de-clasificador"),  
    # Interfaz para elegir el modelo de clasificación

    # ------------------ Procesamiento de datos ------------------
    path('procesamiento/', views.procesamientoLR, name="procesamiento-de-datos-con-LR"),  # Regresión Logística
    path('procesamiento-svc/', views.procesamientoSVC, name="procesamiento-de-datos-con-SVC"),  # Support Vector Classifier
    path('procesamiento-knn/', views.procesamientoKNN, name="procesamiento-de-datos-con-KNN"),  # K-Nearest Neighbors
    path('procesamiento-tree/', views.procesamientoTREE, name="procesamiento-de-datos-con-TREE"),  # Árbol de Decisión
    path('procesamiento-random-forest/', views.procesamientoRandomForest, name="procesamiento-de-datos-con-RANDOM-FOREST"),  # Random Forest
    path('procesamiento-random-naive-bayes/', views.procesamientoNaiveBayes, name="procesamiento-de-datos-con-NAIVE-BAYES"),  # Naive Bayes
    path('procesamiento-gradient-boosting/', views.procesamientoGradientBoosting, name="procesamiento-de-datos-con-GRADIENT-BOOSTING"),  # Gradient Boosting
    path('procesamiento-gradient-sgd/', views.procesamientoSGD, name="procesamiento-de-datos-con-SGD"),  # Stochastic Gradient Descent
    path('procesamiento-adaptive-boosting/', views.procesamientoAdaptiveBoosting, name="procesamiento-de-datos-con-ADAPTIVE_BOOSTING"),  # Adaptive Boosting
    path('procesamiento-xgboost/', views.procesamientoXGBOOST, name="procesamiento-de-datos-con-XGBOOST"),  # XGBoost
    path('procesamiento-cat-boost/', views.procesamientoCatBoost, name="procesamiento-de-datos-con-CAT_BOOST"),  # CatBoost
    # path('procesamiento-light-gbm /',views.procesamientoLightGbm, name="procesamiento-de-datos-con-LIGHT_GBM"),  # LightGBM (comentado)
    path('procesamiento-k-means/', views.procesamientoKMeans, name="procesamiento-de-datos-con-K_MEANS"),  # K-Means Clustering

    # ------------------ Evaluación de Modelos ------------------
    path('accuracy/', views.tablaAccuracy, name="accuracy"),  # Tabla de métricas de precisión

    # ------------------ Comparación de imágenes ------------------
    path('comparar-imagenes/', views.graficarImg, name="comparar-imagenes")  # Funcionalidad para visualizar comparación de imágenes
]
