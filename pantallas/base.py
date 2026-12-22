from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QScrollArea, QMenu
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon, QPixmap

# Pantalla Base
class PantallaBase(QWidget):

    def __init__(self):
        super().__init__()

        # Layout principal
        self.layout_principal = QVBoxLayout(self)
        self.layout_principal.setContentsMargins(0, 0, 0, 0)
        self.layout_principal.setSpacing(0)

        # Cabecera
        self.cabecera = QWidget()
        self.cabecera.setObjectName("cabecera")
        self.cabecera.setFixedHeight(100)
        
        self.layout_cabecera = QHBoxLayout(self.cabecera)
        # Titulo
        self.titulo = QPushButton()
        self.titulo.setObjectName("titulo")
        self.titulo.setIcon(QIcon("estilos/imagenes/logo_jg.png"))
        self.titulo.setIconSize(QSize(240, 80))
        self.titulo.setCursor(Qt.CursorShape.PointingHandCursor)
        # Boton inicio sesion
        self.boton_iniciar_sesion = QPushButton("Iniciar sesión")
        self.boton_iniciar_sesion.setObjectName("boton_iniciar_sesion")
        self.boton_iniciar_sesion.setCursor(Qt.CursorShape.PointingHandCursor)
        # Menu desplegable cuadno esta iniciada la sesion
        self.menu_cuenta = QMenu(self)
        self.menu_cuenta.setObjectName("menu_cuenta")
        self.accion_biblioteca = self.menu_cuenta.addAction("Mi biblioteca")
        self.accion_cerrar_sesion = self.menu_cuenta.addAction("Cerrar sesión")
        
        # Boton cesta
        self.boton_cesta = QPushButton("🛒")
        self.boton_cesta.setObjectName("boton_cesta")
        self.boton_cesta.setCursor(Qt.CursorShape.PointingHandCursor)

        # Distribucion de los elementos de la cabecera
        self.layout_cabecera.addWidget(self.titulo)
        self.layout_cabecera.addStretch()
        self.layout_cabecera.addWidget(self.boton_iniciar_sesion)
        self.layout_cabecera.addWidget(self.boton_cesta)

        self.layout_principal.addWidget(self.cabecera)

        # Espacio para elementos propios de cada pantalla
        self.elementos_cabecera = QHBoxLayout()
        self.layout_cabecera.addLayout(self.elementos_cabecera)

        # Zona Scroll
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QScrollArea.Shape.NoFrame)

        self.scroll.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self.scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        # Contenedor donde cada pantalla añadirá su contenido
        self.contenido = QWidget()

        self.layout_contenido = QVBoxLayout(self.contenido)
        self.layout_contenido.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.layout_contenido.setContentsMargins(0, 0, 0, 0)
        self.layout_contenido.setSpacing(50)

        # Introducimos el contenido dentro de la zona Scroll
        self.scroll.setWidget(self.contenido)

        # Añadimos la zona de scroll entre la cabecera y el footer
        self.layout_principal.addWidget(self.scroll)


        # Footer
        self.footer = QWidget()
        self.footer.setObjectName("footer")
        self.footer.setFixedHeight(100)

        self.layout_footer = QVBoxLayout(self.footer)
        self.layout_footer.setObjectName("layout_footer")

        # Titulo footer
        self.titulo_footer = QLabel()
        self.titulo_footer.setObjectName("titulo_footer")

        pixmap = QPixmap("estilos/imagenes/logo_jg.png")
        self.titulo_footer.setPixmap(pixmap.scaled(
            240, 60, Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation))
        

        self.layout_footer.addWidget(self.titulo_footer)

        self.derechos = QLabel("@ 2026 Just Game - Todos los derechos reservados")
        self.derechos.setObjectName("derechos")

        self.layout_footer.addWidget(self.derechos, alignment=Qt.AlignmentFlag.AlignHCenter)

        self.layout_principal.addWidget(self.footer) # El footer queda fuera de la zona de scroll


    # Metodo para actualizar cabecera segun el estado de la sesion
    def actualizar_cabecera(self, usuario):

        if usuario is None:
            self.boton_iniciar_sesion.setText("Iniciar sesión")
            self.boton_iniciar_sesion.setMenu(None)
        else:
            self.boton_iniciar_sesion.setText("Mi cuenta")
            self.boton_iniciar_sesion.setMenu(self.menu_cuenta)

