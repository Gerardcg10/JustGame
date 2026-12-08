from PySide6.QtWidgets import QLabel, QWidget, QHBoxLayout, QLineEdit, QComboBox, QPushButton, QGridLayout, QVBoxLayout
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QPixmap
from database import obtener_juegos_destacados
from pantallas.base import PantallaBase

# Funcion para crear la tarjeta 
def crear_tarjeta(id_videojuego, nombre, precio, imagen, valoracion): # Parametros que queremos mostrar en la tarjeta

    # Creamos el widget de la tarjeta
    tarjeta = QWidget()
    tarjeta.id_videojuego = id_videojuego
    tarjeta.setFixedSize(180, 300)
    tarjeta.setObjectName("tarjeta")
    tarjeta.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
    
    # Añadimos un layout vertical a la tarjeta
    layout_tarjeta = QVBoxLayout(tarjeta)
    layout_tarjeta.setContentsMargins(0, 10, 0, 10)
    layout_tarjeta.setSpacing(0)
    layout_tarjeta.setAlignment(Qt.AlignmentFlag.AlignHCenter)
    
    # Añadimos la portada
    portada_tarjeta = QLabel()
    portada_tarjeta.setFixedSize(160, 180)
    portada_tarjeta.setObjectName("portada_tarjeta")
    

    ruta_portada_tarjeta = f"estilos/imagenes/{imagen}"
    pixmap = QPixmap(ruta_portada_tarjeta)

    portada_tarjeta.setPixmap(
        pixmap.scaled(
            portada_tarjeta.size(),
            Qt.AspectRatioMode.IgnoreAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
    )
    portada_tarjeta.setAlignment(Qt.AlignmentFlag.AlignCenter)

    layout_tarjeta.addWidget(portada_tarjeta, alignment=Qt.AlignmentFlag.AlignHCenter)

    # Añadimos el titulo
    titulo_tarjeta = QLabel(nombre)
    titulo_tarjeta.setAlignment(Qt.AlignmentFlag.AlignCenter)
    titulo_tarjeta.setWordWrap(True)
    titulo_tarjeta.setObjectName("titulo_tarjeta")

    layout_tarjeta.addWidget(titulo_tarjeta)

    # Añadimos la valoracion
    valoracion_tarjeta = QLabel(str(valoracion) + " ⭐")
    valoracion_tarjeta.setAlignment(Qt.AlignmentFlag.AlignCenter)
    valoracion_tarjeta.setWordWrap(True)
    valoracion_tarjeta.setObjectName("valoracion_tarjeta")

    layout_tarjeta.addWidget(valoracion_tarjeta)

    # Añadimos el precio
    precio_tarjeta = QLabel("Desde: " + str(precio) + " €")
    precio_tarjeta.setAlignment(Qt.AlignmentFlag.AlignCenter)
    precio_tarjeta.setWordWrap(True)
    precio_tarjeta.setObjectName("precio_tarjeta")

    layout_tarjeta.addWidget(precio_tarjeta)

    # Añadimos el botón para ir al detalle
    boton_detalle_tarjeta = QPushButton("👁")
    boton_detalle_tarjeta.setCursor(Qt.CursorShape.PointingHandCursor)
    boton_detalle_tarjeta.setObjectName("boton_detalle_tarjeta")
    tarjeta.boton_detalle_tarjeta = boton_detalle_tarjeta

    layout_tarjeta.addWidget(boton_detalle_tarjeta)

    return tarjeta

class PantallaHome(PantallaBase):

    def __init__(self):
        super().__init__()

        self.layout_principal.setSpacing(30)
        self.videojuegos_destacados = QLabel("Top videojuegos más destacados")
        self.videojuegos_destacados.setObjectName("videojuegos_destacados")
        self.videojuegos_destacados.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.layout_contenido.addWidget(self.videojuegos_destacados)

        # Contenedor para mostrar videojuegos
        self.contenedor_videojuegos_home = QWidget() # Añadimos contenedor

        self.layout_contenedor_videojuegos_home = QGridLayout(self.contenedor_videojuegos_home) # Añadimos un layout de filas y columnas para mostrar los juegos
        self.layout_contenedor_videojuegos_home.setSpacing(25)
        
        self.layout_contenido.addWidget(self.contenedor_videojuegos_home)


        # Metodo para mostrar los videojuegos recorriendo con un for la lista de los videojuegos
        videojuegos = obtener_juegos_destacados() # Llamamos a la funcion para obtener juegos destacados
        self.tarjetas = [] # Lista vacia para guardar las tarjetas

        for fila, videojuego in enumerate(videojuegos):
            id_videojuego, nombre, genero, valoracion, precio, imagen, descripcion = videojuego

            tarjeta = crear_tarjeta(id_videojuego, nombre, precio, imagen, valoracion)

            self.tarjetas.append(tarjeta) # Guardamos la tarjeta en la lista vacia de tarjetas 

            self.layout_contenedor_videojuegos_home.addWidget(tarjeta, fila // 5, fila % 5)

        self.boton_catalogo = QPushButton("Ver catálogo completo")
        self.boton_catalogo.setObjectName("boton_catalogo")
        self.boton_catalogo.setCursor(Qt.CursorShape.PointingHandCursor)
        self.layout_contenido.addWidget(self.boton_catalogo, alignment= Qt.AlignmentFlag.AlignHCenter)
        self.boton_catalogo.setFixedSize(200, 40)
