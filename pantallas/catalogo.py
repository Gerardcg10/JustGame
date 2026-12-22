from PySide6.QtWidgets import QLabel, QWidget, QHBoxLayout, QLineEdit, QComboBox, QPushButton, QGridLayout, QVBoxLayout
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QPixmap
from database import obtener_juegos
from pantallas.base import PantallaBase
from pantallas.home import crear_tarjeta



class PantallaCatalogo(PantallaBase):

    def __init__(self):

        
        super().__init__()
        # Guardamos el género seleccionado por el usuario
        self.genero_seleccionado = None
        # Guardamos el texto introducido en el buscador
        self.texto_busqueda = ""
        # Guardamos el criterio de ordenación seleccionado
        self.orden_seleccionado = "Ordenar por"
        # Guardaremos la función que permite abrir la pantalla detalle
        self.abrir_detalle = None


        
        # Buscador
        # Creamos el contenedor principal del buscador
        self.buscador = QWidget()
        self.buscador.setObjectName("buscador")
        self.buscador.setMinimumWidth(0)
        self.buscador.setMinimumHeight(50)
        
        # Layout horizontal para el buscador
        self.layout_buscador = QHBoxLayout(self.buscador)
        self.layout_buscador.setContentsMargins(10, 5, 10, 5)
        self.layout_buscador.setSpacing(6)

        # Barra de búsqueda donde el usuario escribirá el videojuego
        self.buscador_nombre = QLineEdit()
        self.buscador_nombre.setObjectName("buscador_nombre")
        self.buscador_nombre.setFixedSize(250, 40)

        # Creamos el botón de búsqueda
        self.boton_buscador = QPushButton("Buscar")
        self.boton_buscador.setObjectName("boton_buscador")
        self.boton_buscador.setFixedSize(85, 40)

        # Al pulsar el botón ejecutamos el método buscar_videojuego
        self.boton_buscador.clicked.connect(self.buscar_videojuego)

        # Creamos un contenedor para agrupar el campo de texto y el botón
        self.grupo_busqueda = QWidget()
        self.grupo_busqueda.setObjectName("grupo_busqueda")
        self.grupo_busqueda.setFixedSize(335, 40)

        # Layout horizontal del grupo de búsqueda
        self.layout_grupo_busqueda = QHBoxLayout(self.grupo_busqueda)
        self.layout_grupo_busqueda.setContentsMargins(0, 0, 0, 0)
        self.layout_grupo_busqueda.setSpacing(0)

        # Añadimos el buscador y el botón al grupo
        self.layout_grupo_busqueda.addWidget(self.buscador_nombre)
        self.layout_grupo_busqueda.addWidget(self.boton_buscador)

        # Añadimos el grupo al contenedor principal del buscador
        self.layout_buscador.addWidget(self.grupo_busqueda)

        self.layout_buscador.addStretch()

        # Añadimos el buscador al contenido de la pantalla
        self.layout_contenido.addWidget(self.buscador)



        # Titulo del catálogo
        self.titulo_catalogo = QLabel("Catálogo de videojuegos")
        self.titulo_catalogo.setObjectName("titulo_catalogo")
        self.titulo_catalogo.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.layout_contenido.addWidget(self.titulo_catalogo)


        
        # FILTRO POR GÉNERO
        # Creamos el contenedor de los botones de género
        self.generos = QWidget()
        self.generos.setObjectName("generos")
        self.generos.setMinimumWidth(0)
        self.generos.setFixedHeight(50)

        # Layout horizontal para distribuir los botones
        self.layout_generos = QHBoxLayout(self.generos)
        self.layout_generos.setContentsMargins(10, 5, 10, 5)
        self.layout_generos.setSpacing(6)

        # Lista de géneros disponibles en el catálogo
        generos = ["Acción", "Aventuras", "Carreras", "Deportes", "Estrategia", "RPG", "Shooter", "Terror"]
        
        # Recorremos la lista para crear un botón por cada género
        for genero in generos:

            boton_generos = QPushButton(genero)
            boton_generos.setCursor(Qt.CursorShape.PointingHandCursor)
            boton_generos.setObjectName("boton_generos")
            boton_generos.setFixedSize(100, 50)

            # Al pulsar un botón, enviamos su género al método filtrar_genero
            # g=genero permite conservar el género correspondiente a cada botón
            boton_generos.clicked.connect(
                lambda checked=False, g=genero: self.filtrar_genero(g)
            )

            # Añadimos el botón creado al layout de géneros
            self.layout_generos.addWidget(boton_generos)


        
        # Desplegable ordenación
        # Creamos el desplegable
        self.desplegable_filtros = QComboBox()
        self.desplegable_filtros.setObjectName("desplegable_filtros")
        self.desplegable_filtros.setFixedSize(100, 30)

        # Añadimos las opciones de ordenación disponibles
        self.desplegable_filtros.addItem("Ordenar por")
        self.desplegable_filtros.addItem("Nombre (A-Z)")
        self.desplegable_filtros.addItem("Nombre (Z-A)")
        self.desplegable_filtros.addItem("Precio (Menor-Mayor)")
        self.desplegable_filtros.addItem("Precio (Mayor-Menor)")
        self.desplegable_filtros.addItem("Valoración")

        # Cuando cambia la opción, enviamos su texto al método cambiar_orden
        self.desplegable_filtros.currentTextChanged.connect(
            self.cambiar_orden
        )

        # Recorremos las opciones del desplegable para centrar sus textos
        for i in range(self.desplegable_filtros.count()):

            self.desplegable_filtros.setItemData(
                i,
                Qt.AlignmentFlag.AlignCenter,
                Qt.ItemDataRole.TextAlignmentRole
            )

        # Añadimos el desplegable junto a los botones de género
        self.layout_generos.addWidget(self.desplegable_filtros)

        # Añadimos el contenedor de filtros al contenido
        self.layout_contenido.addWidget(self.generos)


        
        # CONTENEDOR DE VIDEOJUEGOS
        # Creamos el widget que contendrá las tarjetas
        self.contenedor_videojuegos_catalogo = QWidget()

        # Creamos un layout de filas y columnas
        self.layout_contenedor_videojuegos_catalogo = QGridLayout(
            self.contenedor_videojuegos_catalogo
        )

        self.layout_contenedor_videojuegos_catalogo.setSpacing(25)

        # Añadimos el contenedor al contenido de la pantalla
        self.layout_contenido.addWidget(
            self.contenedor_videojuegos_catalogo
        )


        # Recuperamos todos los videojuegos de la base de datos
        videojuegos = obtener_juegos()

        # Creamos una lista para guardar las tarjetas iniciales
        self.tarjetas = []

        # Recorremos los videojuegos y su posición
        for fila, videojuego in enumerate(videojuegos):

            # Separamos los datos de cada videojuego
            id_videojuego, nombre, genero, valoracion, precio, imagen, descripcion = videojuego

            # Reutilizamos la función crear_tarjeta de home.py
            tarjeta = crear_tarjeta(
                id_videojuego,
                nombre,
                precio,
                imagen,
                valoracion
            )

            # Guardamos la tarjeta en nuestra lista
            self.tarjetas.append(tarjeta)

            # Añadimos la tarjeta al grid
            # fila // 5 calcula la fila
            # fila % 5 calcula la columna
            self.layout_contenedor_videojuegos_catalogo.addWidget(
                tarjeta, fila // 5, fila % 5
            )


    # Método para buscar videojuegos
    def buscar_videojuego(self, checked=False):

        # Recuperamos el texto escrito por el usuario, strip() elimina los espacios del principio y del final
        self.texto_busqueda = self.buscador_nombre.text().strip()

        # Volvemos a mostrar los videojuegos aplicando la búsqueda, el género y la ordenación seleccionada
        self.cambiar_orden(self.orden_seleccionado)


    
    # Método para filtrar por género
    def filtrar_genero(self, genero):

        # Guardamos el género seleccionado por el usuario
        self.genero_seleccionado = genero

        # Recuperamos todos los videojuegos de la base de datos
        videojuegos = obtener_juegos()

        # Mientras queden elementos en el layout, los eliminamos
        while self.layout_contenedor_videojuegos_catalogo.count() > 0:

            # Extraemos el primer elemento del layout
            elemento = self.layout_contenedor_videojuegos_catalogo.takeAt(0)

            # Recuperamos el widget asociado al elemento
            tarjeta = elemento.widget()

            # Si hay una tarjeta, la eliminamos
            if tarjeta:
                tarjeta.deleteLater()

        # Reiniciamos la posición de las tarjetas
        fila = 0

        # Recorremos todos los videojuegos
        for videojuego in videojuegos:

            # Comprobamos si el género coincide con el seleccionado
            if videojuego["genero"] == genero:

                # Creamos una tarjeta con los datos del videojuego
                tarjeta = crear_tarjeta(
                    videojuego["id_videojuego"],
                    videojuego["nombre"],
                    videojuego["precio"],
                    videojuego["imagen"],
                    videojuego["valoracion"]
                )

                # Conectamos el boton de detalle de la tarjeta
                tarjeta.boton_detalle_tarjeta.clicked.connect(
                    lambda checked=False, t=tarjeta: self.abrir_detalle(t.id_videojuego)
                )

                # Añadimos la tarjeta al grid
                self.layout_contenedor_videojuegos_catalogo.addWidget(
                    tarjeta, fila // 5, fila % 5
                )

                # Avanzamos a la siguiente posición
                fila += 1


    
    # Método para ordenar videojuegos
    def cambiar_orden(self, orden_seleccionado):

        # Guardamos el criterio de ordenación seleccionado
        self.orden_seleccionado = orden_seleccionado

        # Recuperamos todos los videojuegos
        videojuegos = obtener_juegos()

        # Creamos una lista para guardar los videojuegos filtrados
        videojuegos_filtrados = []


        
        # Paso 1: filtrar por género
        # Comprobamos si el usuario ha seleccionado algún género
        if self.genero_seleccionado:

            # Recorremos todos los videojuegos
            for videojuego in videojuegos:

                # Si el género coincide, añadimos el videojuego a la lista
                if videojuego["genero"] == self.genero_seleccionado:

                    videojuegos_filtrados.append(videojuego)

        else:

            # Si no hay género seleccionado, conservamos todos los juegos
            videojuegos_filtrados = videojuegos

        # Paso 2: filtrar por nombre
        # Comprobamos si el usuario ha escrito algún texto
        if self.texto_busqueda:

            # Creamos una lista para guardar las coincidencias
            videojuegos_busqueda = []

            # Recorremos los videojuegos que han superado el filtro de género
            for videojuego in videojuegos_filtrados:

                # Convertimos ambos textos a minúsculas para compararlos sin distinguir entre mayúsculas y minúsculas
                if self.texto_busqueda.lower() in videojuego["nombre"].lower():

                    videojuegos_busqueda.append(videojuego)

            # Sustituimos la lista anterior por los resultados de la búsqueda
            videojuegos_filtrados = videojuegos_busqueda


    
        # Paso 3: ordenar
        # Ordenamos alfabéticamente de la A a la Z
        if orden_seleccionado == "Nombre (A-Z)":

            videojuegos_ordenados = sorted(
                videojuegos_filtrados,
                key=lambda videojuego: videojuego["nombre"]
            )

        # Ordenamos alfabéticamente de la Z a la A
        elif orden_seleccionado == "Nombre (Z-A)":

            videojuegos_ordenados = sorted(
                videojuegos_filtrados,
                key=lambda videojuego: videojuego["nombre"],
                reverse=True
            )

        # Ordenamos del videojuego más caro al más barato
        elif orden_seleccionado == "Precio (Mayor-Menor)":

            videojuegos_ordenados = sorted(
                videojuegos_filtrados,
                key=lambda videojuego: videojuego["precio"],
                reverse=True
            )

        # Ordenamos del videojuego más barato al más caro
        elif orden_seleccionado == "Precio (Menor-Mayor)":

            videojuegos_ordenados = sorted(
                videojuegos_filtrados,
                key=lambda videojuego: videojuego["precio"]
            )

        # Ordenamos de mayor a menor valoración
        elif orden_seleccionado == "Valoración":

            videojuegos_ordenados = sorted(
                videojuegos_filtrados,
                key=lambda videojuego: videojuego["valoracion"],
                reverse=True
            )

        else:

            # Si no hay ordenación seleccionada, mantenemos el orden original
            videojuegos_ordenados = videojuegos_filtrados


      
        # Paso 4: eliminamos tarjetas
        # Eliminamos las tarjetas anteriores para evitar duplicados
        while self.layout_contenedor_videojuegos_catalogo.count() > 0:

            elemento = self.layout_contenedor_videojuegos_catalogo.takeAt(0)

            tarjeta = elemento.widget()

            if tarjeta:
                tarjeta.deleteLater()
 
        # Paso 5: Mostramos las tarjetas
        # Reiniciamos la posición de las tarjetas
        fila = 0

        # Recorremos los videojuegos filtrados y ordenados
        for videojuego in videojuegos_ordenados:

            # Creamos una tarjeta por cada videojuego
            tarjeta = crear_tarjeta(
                videojuego["id_videojuego"],
                videojuego["nombre"],
                videojuego["precio"],
                videojuego["imagen"],
                videojuego["valoracion"]
            )

            # Conectamos el oton de detalle de la tarjeta
            tarjeta.boton_detalle_tarjeta.clicked.connect(
                lambda checked=False, t=tarjeta: self.abrir_detalle(t.id_videojuego)
            )

            # Añadimos la tarjeta a su posición correspondiente
            self.layout_contenedor_videojuegos_catalogo.addWidget(
                tarjeta, fila // 5, fila % 5
            )

            # Avanzamos a la siguiente posición
            fila += 1