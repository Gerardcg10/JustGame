from PySide6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Qt
from pantallas.base import PantallaBase


class PantallaConfirmacion(PantallaBase):

    def __init__(self):
        super().__init__()

        # Configuramos el layout principal
        self.layout_contenido.setSpacing(20)
        self.layout_contenido.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Creamos el contenedor de confirmacion
        self.contenedor_confirmacion = QWidget()
        self.contenedor_confirmacion.setObjectName("contenedor_confirmacion")
        self.contenedor_confirmacion.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.contenedor_confirmacion.setFixedSize(900, 500)

        # Creamos el layout vertical del contenedor
        self.layout_confirmacion = QVBoxLayout(self.contenedor_confirmacion)
        self.layout_confirmacion.setSpacing(20)
        self.layout_confirmacion.setContentsMargins(40, 40, 40, 40)
        self.layout_confirmacion.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Icono de confirmacion
        self.icono_confirmacion = QLabel("✓")
        self.icono_confirmacion.setObjectName("icono_confirmacion")
        self.icono_confirmacion.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Titulo de confirmacion
        self.texto_confirmacion = QLabel("¡Compra realizada correctamente!")
        self.texto_confirmacion.setObjectName("texto_confirmacion")
        self.texto_confirmacion.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Texto informativo
        self.texto_confirmacion1 = QLabel("Tus videojuegos ya están disponibles en tu biblioteca")
        self.texto_confirmacion1.setObjectName("texto_confirmacion1")
        self.texto_confirmacion1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Creamos el layout horizontal para los botones
        self.layout_botones_confirmacion = QHBoxLayout()
        self.layout_botones_confirmacion.setSpacing(20)
        self.layout_botones_confirmacion.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Boton para volver al catalogo
        self.boton_confirmacion_a_catalogo = QPushButton("Volver al catálogo")
        self.boton_confirmacion_a_catalogo.setObjectName("boton_confirmacion_a_catalogo")
        self.boton_confirmacion_a_catalogo.setFixedSize(220, 45)
        self.boton_confirmacion_a_catalogo.setCursor(Qt.CursorShape.PointingHandCursor)

        # Boton para navegar a la biblioteca
        self.boton_confirmacion_a_biblioteca = QPushButton("Ir a mi biblioteca")
        self.boton_confirmacion_a_biblioteca.setObjectName("boton_confirmacion_a_biblioteca")
        self.boton_confirmacion_a_biblioteca.setFixedSize(220, 45)
        self.boton_confirmacion_a_biblioteca.setCursor(Qt.CursorShape.PointingHandCursor)

        # Añadimos los botones al layout horizontal
        self.layout_botones_confirmacion.addWidget(self.boton_confirmacion_a_catalogo)
        self.layout_botones_confirmacion.addWidget(self.boton_confirmacion_a_biblioteca)

        # Añadimos los elementos al layout vertical
        self.layout_confirmacion.addWidget(self.icono_confirmacion)
        self.layout_confirmacion.addWidget(self.texto_confirmacion)
        self.layout_confirmacion.addWidget(self.texto_confirmacion1)
        self.layout_confirmacion.addLayout(self.layout_botones_confirmacion)

        # Añadimos el contenedor a la pantalla
        self.layout_contenido.addWidget(self.contenedor_confirmacion)