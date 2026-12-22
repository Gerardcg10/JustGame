from PySide6.QtWidgets import QLabel, QWidget, QHBoxLayout, QLineEdit, QPushButton, QGridLayout, QVBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from database import obtener_biblioteca
from pantallas.base import PantallaBase


class PantallaBiblioteca(PantallaBase):

    def __init__(self):

        super().__init__()

        # Guardamos el identificador del usuario
        self.id_usuario = None

        # Guardamos el texto introducido en el buscador
        self.texto_busqueda = ""


        # BUSCADOR
        self.buscador = QWidget()
        self.buscador.setObjectName("buscador")
        self.buscador.setMinimumWidth(0)
        self.buscador.setMinimumHeight(50)

        self.layout_buscador = QHBoxLayout(self.buscador)
        self.layout_buscador.setContentsMargins(10, 5, 10, 5)
        self.layout_buscador.setSpacing(6)

        # Campo de búsqueda
        self.buscador_nombre = QLineEdit()
        self.buscador_nombre.setObjectName("buscador_nombre")
        self.buscador_nombre.setFixedSize(250, 40)
        self.buscador_nombre.setPlaceholderText("Buscar videojuego...")

        # Botón de búsqueda
        self.boton_buscador = QPushButton("Buscar")
        self.boton_buscador.setObjectName("boton_buscador")
        self.boton_buscador.setFixedSize(85, 40)

        # Vinculamos el botón con el método de búsqueda
        self.boton_buscador.clicked.connect(self.buscar_videojuego)

        # Agrupamos el campo de texto y el botón
        self.grupo_busqueda = QWidget()
        self.grupo_busqueda.setObjectName("grupo_busqueda")
        self.grupo_busqueda.setFixedSize(335, 40)

        self.layout_grupo_busqueda = QHBoxLayout(self.grupo_busqueda)
        self.layout_grupo_busqueda.setContentsMargins(0, 0, 0, 0)
        self.layout_grupo_busqueda.setSpacing(0)

        self.layout_grupo_busqueda.addWidget(self.buscador_nombre)
        self.layout_grupo_busqueda.addWidget(self.boton_buscador)

        self.layout_buscador.addWidget(self.grupo_busqueda)
        self.layout_buscador.addStretch()

        self.layout_contenido.addWidget(self.buscador)


        # TÍTULO DE LA BIBLIOTECA
        self.titulo_biblioteca = QLabel("Mi biblioteca")
        self.titulo_biblioteca.setObjectName("titulo_biblioteca")
        self.titulo_biblioteca.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.layout_contenido.addWidget(self.titulo_biblioteca)


        # CONTENEDOR DE VIDEOJUEGOS
        self.contenedor_videojuegos_biblioteca = QWidget()

        # Creamos un layout de filas y columnas
        self.layout_contenedor_videojuegos_biblioteca = QGridLayout(
            self.contenedor_videojuegos_biblioteca
        )

        self.layout_contenedor_videojuegos_biblioteca.setSpacing(25)

        self.layout_contenido.addWidget(
            self.contenedor_videojuegos_biblioteca
        )


    # METODO PARA CREAR LAS TARJETAS DE LA BIBLIOTECA
    def crear_tarjeta_biblioteca(self, nombre, imagen, nombre_edicion):

        # Creamos el widget de la tarjeta
        tarjeta = QWidget()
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

        layout_tarjeta.addWidget(
            portada_tarjeta,
            alignment=Qt.AlignmentFlag.AlignHCenter
        )

        # Añadimos el título
        titulo_tarjeta = QLabel(nombre)
        titulo_tarjeta.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titulo_tarjeta.setWordWrap(True)
        titulo_tarjeta.setObjectName("titulo_tarjeta")

        layout_tarjeta.addWidget(titulo_tarjeta)

        # Añadimos la edición adquirida
        edicion_tarjeta = QLabel("Edición " + nombre_edicion)
        edicion_tarjeta.setAlignment(Qt.AlignmentFlag.AlignCenter)
        edicion_tarjeta.setWordWrap(True)
        edicion_tarjeta.setObjectName("precio_tarjeta")

        layout_tarjeta.addWidget(edicion_tarjeta)

        # Dejamos el espacio sobrante en la parte inferior
        layout_tarjeta.addWidget(edicion_tarjeta)

        return tarjeta


    # METODO PARA MOSTRAR LOS VIDEOJUEGOS
    def mostrar_biblioteca(self, id_usuario):

        # Guardamos el identificador del usuario
        self.id_usuario = id_usuario

        # Recuperamos los videojuegos adquiridos
        videojuegos = obtener_biblioteca(id_usuario)

        # Eliminamos las tarjetas anteriores
        while self.layout_contenedor_videojuegos_biblioteca.count() > 0:

            elemento = self.layout_contenedor_videojuegos_biblioteca.takeAt(0)
            tarjeta = elemento.widget()

            if tarjeta:
                tarjeta.deleteLater()

        # Reiniciamos la posición de las tarjetas
        fila = 0

        # Recorremos los videojuegos adquiridos
        for videojuego in videojuegos:

            # Comprobamos si coincide con la búsqueda
            if self.texto_busqueda.lower() in videojuego["nombre"].lower():

                # Creamos la tarjeta del videojuego
                tarjeta = self.crear_tarjeta_biblioteca(
                    videojuego["nombre"],
                    videojuego["imagen"],
                    videojuego["nombre_edicion"]
                )

                # Añadimos la tarjeta al grid
                self.layout_contenedor_videojuegos_biblioteca.addWidget(
                    tarjeta, fila // 5, fila % 5
                )

                fila += 1


    # METODO PARA BUSCAR VIDEOJUEGOS
    def buscar_videojuego(self):

        # Recuperamos el texto introducido en el buscador
        self.texto_busqueda = self.buscador_nombre.text().strip()

        # Actualizamos los videojuegos mostrados
        self.mostrar_biblioteca(self.id_usuario)