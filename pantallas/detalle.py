from pantallas.base import PantallaBase
from database import obtener_juego
from database import obtener_ediciones
from PySide6.QtWidgets import QLabel, QWidget, QPushButton, QGridLayout, QComboBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap



class PantallaDetalle(PantallaBase):

    def __init__(self):
        super().__init__()

        self.id_videojuego = None # Variable para guardar ID del videojuego seleccionado
        self.id_edicion = None # Variable para guardar ID edicion seleccionada

        # Tarjeta videojuego
        self.tarjeta_detalle = QWidget()
        self.tarjeta_detalle.setFixedSize(900, 500)
        self.tarjeta_detalle.setObjectName("tarjeta_detalle")
        self.tarjeta_detalle.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        # Centrar la tarjeta en el layout principal
        self.layout_contenido.setSpacing(20)
        self.layout_contenido.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Layout interior de la tarjetaç
        self.layout_tarjeta_detalle = QGridLayout(self.tarjeta_detalle)
        self.layout_tarjeta_detalle.setContentsMargins(40, 35, 40, 35)
        self.layout_tarjeta_detalle.setHorizontalSpacing(40)
        self.layout_tarjeta_detalle.setVerticalSpacing(12)

        # Portada tarjeta
        self.portada_tarjeta_detalle = QLabel()
        self.portada_tarjeta_detalle.setFixedSize(260, 370)
        self.portada_tarjeta_detalle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.portada_tarjeta_detalle.setObjectName("portada_tarjeta_detalle")

        # Nombre tarjeta
        self.nombre_tarjeta_detalle = QLabel()
        self.nombre_tarjeta_detalle.setObjectName("nombre_tarjeta_detalle")
        self.nombre_tarjeta_detalle.setWordWrap(True) # Permite salto de linea
        self.nombre_tarjeta_detalle.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        # Genero tarjeta
        self.genero_tarjeta_detalle = QLabel()
        self.genero_tarjeta_detalle.setObjectName("genero_tarjeta_detalle")

        # Valoracion tarjeta
        self.valoracion_tarjeta_detalle = QLabel()
        self.valoracion_tarjeta_detalle.setObjectName("valoracion_tarjeta_detalle")

        # Elegir edición
        self.elegir_edicion = QComboBox()
        self.elegir_edicion.setObjectName("elegir_edicion")
        self.elegir_edicion.setFixedSize(300, 45)
        self.elegir_edicion.currentIndexChanged.connect(self.cambiar_edicion) # Cuando el usuario selecciona una edicion, ejecuta la funcion CAMBIAR_EDICION

        # Precio tarjeta
        self.precio_tarjeta_detalle = QLabel()
        self.precio_tarjeta_detalle.setObjectName("precio_tarjeta_detalle")

        # Descripcion tarjeta
        self.descripcion_tarjeta_detalle = QLabel()
        self.descripcion_tarjeta_detalle.setObjectName("descripcion_tarjeta_detalle")
        self.descripcion_tarjeta_detalle.setWordWrap(True) # Permite salto de linea
        self.descripcion_tarjeta_detalle.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

        # Boton añadir cesta
        self.boton_añadir_cesta = QPushButton("Añadir 🛒")
        self.boton_añadir_cesta.setObjectName("boton_anadir_cesta")
        self.boton_añadir_cesta.setCursor(Qt.CursorShape.PointingHandCursor)
        self.boton_añadir_cesta.setFixedSize(220, 48)

        # Distribucion de widgets en el grid de la tarjeta
        self.layout_tarjeta_detalle.addWidget(self.portada_tarjeta_detalle, 0, 0, 6, 1, Qt.AlignmentFlag.AlignCenter)

        self.layout_tarjeta_detalle.addWidget(self.nombre_tarjeta_detalle, 0, 1)

        self.layout_tarjeta_detalle.addWidget(self.genero_tarjeta_detalle, 1, 1)

        self.layout_tarjeta_detalle.addWidget(self.valoracion_tarjeta_detalle, 2, 1)

        self.layout_tarjeta_detalle.addWidget(self.descripcion_tarjeta_detalle, 3, 1)

        self.layout_tarjeta_detalle.addWidget(self.elegir_edicion, 4, 1)

        self.layout_tarjeta_detalle.addWidget(self.precio_tarjeta_detalle, 5, 1)

        self.layout_tarjeta_detalle.addWidget(self.boton_añadir_cesta, 6, 1, alignment=Qt.AlignmentFlag.AlignLeft)

        # Distribución de columnas y filas
        self.layout_tarjeta_detalle.setColumnStretch(0, 2)
        self.layout_tarjeta_detalle.setColumnStretch(1, 3)

        self.layout_tarjeta_detalle.setRowStretch(0, 2)
        self.layout_tarjeta_detalle.setRowStretch(1, 1)
        self.layout_tarjeta_detalle.setRowStretch(2, 1)
        self.layout_tarjeta_detalle.setRowStretch(3, 3)
        self.layout_tarjeta_detalle.setRowStretch(4, 1)
        self.layout_tarjeta_detalle.setRowStretch(5, 1)

        self.layout_contenido.addWidget(self.tarjeta_detalle)

    # Cargar datos del videojuego
    def mostrar_videojuego(self, id_videojuego):

        self.id_videojuego = id_videojuego
        self.ediciones = obtener_ediciones(id_videojuego)  # Recuperamos todas las ediciones del videojuego

        videojuego = obtener_juego(id_videojuego) # Recuperamos la informacion del videojuego

        self.elegir_edicion.clear() # Limpiamos el desplegable para evitar duplicados

        for edicion in self.ediciones: # Recorremos las ediciones del videojuego

            self.elegir_edicion.addItem(edicion["nombre_edicion"]) # Añadimos el nombre de cada edición al desplegable

        id_videojuego, nombre, genero, valoracion, precio, imagen, descripcion = videojuego # Sacamos los datos del videojuego

        self.nombre_tarjeta_detalle.setText(nombre)
        self.genero_tarjeta_detalle.setText(f"Género: {genero}")
        self.valoracion_tarjeta_detalle.setText(f"Valoración: {valoracion} ⭐")
        self.descripcion_tarjeta_detalle.setText(descripcion)

        ruta_imagen = f"estilos/imagenes/{imagen}"
        pixmap = QPixmap(ruta_imagen)

        self.portada_tarjeta_detalle.setPixmap(
            pixmap.scaled(
                self.portada_tarjeta_detalle.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )

    # Metodo para cambiar el precio segun la edicion seleccionada
    def cambiar_edicion(self, posicion_edicion):

        if posicion_edicion == -1: # Comprobamos que hay una edicion seleccionada
            self.id_edicion = None
            return

        edicion = self.ediciones[posicion_edicion] # Recuperamos la edicion seleccionada

        self.id_edicion = edicion["id_edicion"]

        precio = edicion["precio_edicion"] # Obtenemos el precio de la edicion

        self.precio_tarjeta_detalle.setText(f"Precio: {precio} €") # Actualizamos el precio