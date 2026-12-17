from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QWidget, QPushButton, QGridLayout, QVBoxLayout, QHBoxLayout, QComboBox
from pantallas.base import PantallaBase
from PySide6.QtGui import QPixmap
from database import obtener_juego, obtener_ediciones


class PantallaCesta(PantallaBase):

    def __init__(self):
        super().__init__()

        self.total = 0 # Importe total de la cesta

        # Boton para volver al catalogo
        self.boton_cesta_a_catalogo = QPushButton("← Volver al catálogo")
        self.boton_cesta_a_catalogo.setObjectName("boton_cesta_a_catalogo")
        self.boton_cesta_a_catalogo.setFixedSize(190, 40)
        self.boton_cesta_a_catalogo.setCursor(Qt.CursorShape.PointingHandCursor)

        self.layout_contenido.addWidget(self.boton_cesta_a_catalogo, alignment=Qt.AlignmentFlag.AlignLeft) # Añadimos el boton al contenido principal
        self.layout_contenido.setSpacing(20)
        self.layout_contenido.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Contenedor princiapl
        self.contenedor_cesta = QWidget()
        self.contenedor_cesta.setFixedSize(900, 500)
        self.contenedor_cesta.setObjectName("contenedor_cesta")
        self.contenedor_cesta.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self.layout_contenedor_cesta = QHBoxLayout(self.contenedor_cesta)
        self.layout_contenedor_cesta.setContentsMargins(30, 25, 30, 25)

        # Contenedor de los videojuegos
        self.cantidad_cesta = QWidget()
        self.cantidad_cesta.setObjectName("cantidad_cesta")

        self.layout_cantidad_cesta = QGridLayout(self.cantidad_cesta)
        self.layout_cantidad_cesta.setContentsMargins(20, 15, 20, 15)
        self.layout_cantidad_cesta.setHorizontalSpacing(25)
        self.layout_cantidad_cesta.setVerticalSpacing(15)
        self.layout_cantidad_cesta.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.layout_cantidad_cesta.setColumnStretch(1, 1)

        # Layout izquierdo
        self.layout_izquierda_cesta = QVBoxLayout()
        self.layout_izquierda_cesta.setSpacing(20)
        self.layout_izquierda_cesta.setObjectName("layout_izquierda_cesta")
        self.layout_izquierda_cesta.addWidget(self.cantidad_cesta)

         # Total de la cesta
        self.total_cesta = QLabel("Total: 0,00 €")
        self.total_cesta.setObjectName("total_cesta")
        self.total_cesta.setFixedHeight(60)
        self.total_cesta.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.layout_izquierda_cesta.addWidget(self.total_cesta)

        # Boton para tramitar la compra
        self.boton_tramitar_compra = QPushButton("Tramitar compra →")
        self.boton_tramitar_compra.setObjectName("boton_tramitar_compra")
        self.boton_tramitar_compra.setFixedSize(220, 45)
        self.boton_tramitar_compra.setCursor(Qt.CursorShape.PointingHandCursor)

         # Añadimos el boton debajo del total y alineado a la derecha
        self.layout_izquierda_cesta.addWidget(self.boton_tramitar_compra, alignment=Qt.AlignmentFlag.AlignRight)

        # Añadimos el layout izquierdo al contenedor principal
        self.layout_contenedor_cesta.addLayout(self.layout_izquierda_cesta, 2)

        # Añadimos el contenedor principal al contenido princiapl
        self.layout_contenido.addWidget(self.contenedor_cesta, alignment=Qt.AlignmentFlag.AlignCenter)

    # Metodo para mostrar la cesta, recibe el diccionario con los juegos y sus ediciones
    def mostrar_cesta(self, juegos_cesta):

        self.total = 0 # Importe total de la cesta

        # Limpiamos los videojuegos que se muestran en la cesta
        while self.layout_cantidad_cesta.count():

            elemento_cesta = self.layout_cantidad_cesta.takeAt(0) # Guardamos en la variable el elemento de la cesta para poder eliminarlo

            if elemento_cesta.widget(): # Si hay elemento lo elimnamos
                elemento_cesta.widget().deleteLater()

        # Recorremos los videojuegos y obtenemos su posicion en la cesta
        for fila, id_videojuego in enumerate(juegos_cesta):

            # Recuperamos los datos del videojuego
            juego = obtener_juego(id_videojuego)

            # Recuperamos la edicion seleccionada y las ediciones disponibles
            id_edicion = juegos_cesta[id_videojuego]
            ediciones = obtener_ediciones(id_videojuego)

            nombre = juego[1] # Los numeros indican la posicion de nombre e imagen en la tabla de la bbdd
            imagen = juego[5]

             # Contenedor de los controles
            controles = QWidget()
            controles.setObjectName("controles")

            layout_controles = QHBoxLayout(controles)
            layout_controles.setObjectName("layout_controles")
            layout_controles.setContentsMargins(0, 0, 0, 0)
            layout_controles.setSpacing(8)
            layout_controles.setAlignment(Qt.AlignmentFlag.AlignCenter)

            # Desplegable para seleccionar la edicion
            elegir_edicion = QComboBox()
            elegir_edicion.setObjectName("elegir_edicion_cesta")
            elegir_edicion.setFixedSize(150, 40)
            elegir_edicion.setCursor(Qt.CursorShape.PointingHandCursor)

            # Recorremos las ediciones disponibles
            for posicion_edicion, edicion in enumerate(ediciones):

                # Añadimos el nombre de la edicion al desplegable
                elegir_edicion.addItem(edicion["nombre_edicion"])

                # Seleccionamos la edicion que el usuario tiene en la cesta
                if edicion ["id_edicion"] == id_edicion:

                    elegir_edicion.setCurrentIndex(posicion_edicion)

                    # Recuperamos el precio de la edicion seleccionada
                    precio = edicion["precio_edicion"]

            # Conectamos el desplegable una vez rellenado
            elegir_edicion.currentIndexChanged.connect(lambda posicion_edicion, id=id_videojuego, lista=ediciones:
                                                       self.cambiar_edicion(id, lista[posicion_edicion]["id_edicion"], juegos_cesta))

            layout_controles.addWidget(elegir_edicion)

            # Boton para eliminar el videojuego
            boton_eliminar_cesta = QPushButton("🗑️")
            boton_eliminar_cesta.setObjectName("boton_eliminar_cesta")
            boton_eliminar_cesta.setFixedSize(40, 40)
            boton_eliminar_cesta.setCursor(Qt.CursorShape.PointingHandCursor)

            # Conectamos el boton con el metodo eliminar_videojuego
            boton_eliminar_cesta.clicked.connect(lambda checked=False, id=id_videojuego: self.eliminar_videojuego(id, juegos_cesta))

            layout_controles.addWidget(boton_eliminar_cesta)

            # Portada del videojuego
            portada = QLabel()
            portada.setObjectName("portada_cesta")
            portada.setFixedSize(80, 110)
            portada.setAlignment(Qt.AlignmentFlag.AlignCenter)

            pixmap = QPixmap(f"estilos/imagenes/{imagen}")

            portada.setPixmap(pixmap.scaled(portada.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
            
            # Nombre del videojuego
            nombre_juego = QLabel(nombre)
            nombre_juego.setObjectName("nombre_juego")
            nombre_juego.setWordWrap(True)
            nombre_juego.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

            # Precio de la edicion seleccionada
            precio_juego = QLabel(f"{precio:.2f} €")
            precio_juego.setObjectName("precio_juego_cesta")
            precio_juego.setAlignment(Qt.AlignmentFlag.AlignCenter)

            # Añadimos la portada
            self.layout_cantidad_cesta.addWidget(portada, fila, 0, Qt.AlignmentFlag.AlignCenter)
            
            # Añadimos el nombre
            self.layout_cantidad_cesta.addWidget(nombre_juego, fila, 1)

            # Añadimos el precio
            self.layout_cantidad_cesta.addWidget(precio_juego, fila, 2)

            # Añadimos los controles
            self.layout_cantidad_cesta.addWidget(controles, fila, 3, Qt.AlignmentFlag.AlignCenter)

            # Sumamos el precio de la edicion seleccionada al total
            self.total = self.total + precio

        # Actualizamos el importe total de la cesta
        self.total_cesta.setText(f"Total: {self.total:.2f} €")

    # Metodo para cambiar la edicion de un videojuego
    def cambiar_edicion(self, id_videojuego, id_edicion, juegos_cesta):

        # Actualizamos la edicion del videojuego en el diccionario
        juegos_cesta[id_videojuego] = id_edicion

        # Volvemos a mostrar la cesta con los precios actualizados
        self.mostrar_cesta(juegos_cesta)

    # Metodo para eliminar un videojuego de la cesta
    def eliminar_videojuego(self, id_videojuego, juegos_cesta):

        # Eliminar el videojuego del diccionario
        del juegos_cesta[id_videojuego]

        # Volvemos a mostrar la cesta
        self.mostrar_cesta(juegos_cesta)

