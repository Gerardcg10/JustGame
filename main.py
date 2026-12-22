import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget, QMessageBox
from pantallas.home import PantallaHome
from pantallas.catalogo import PantallaCatalogo
from pantallas.detalle import PantallaDetalle
from pantallas.cesta import PantallaCesta
from pantallas.login import PantallaLogin
from pantallas.registro import PantallaRegistro
from pantallas.pago import PantallaPago
from pantallas.confirmacion import PantallaConfirmacion
from pantallas.biblioteca import PantallaBiblioteca
from database import crear_tabla, introducir_videojuegos, crear_pedido, obtener_biblioteca

# Inicio de la aplicación
app = QApplication(sys.argv)

# Creamos las tablas de la base de datos
crear_tabla()
# Introducimos los videojuegos iniciales
introducir_videojuegos()


# Configuracion QSS
fichero_estilos = open("estilos/estilo.qss", "r", encoding="utf-8")
estilos = fichero_estilos.read()
fichero_estilos.close()
app.setStyleSheet(estilos)


# PANTALLAS #
pantallas = QStackedWidget()

home = PantallaHome()
catalogo = PantallaCatalogo()
detalle = PantallaDetalle()
cesta = PantallaCesta()
login = PantallaLogin()
registro = PantallaRegistro()
pago = PantallaPago()
confirmacion = PantallaConfirmacion()
biblioteca = PantallaBiblioteca()

pantallas.addWidget(home)
pantallas.addWidget(catalogo)
pantallas.addWidget(detalle)
pantallas.addWidget(cesta)
pantallas.addWidget(login)
pantallas.addWidget(registro)
pantallas.addWidget(pago)
pantallas.addWidget(confirmacion)
pantallas.addWidget(biblioteca)

# Muestra siempre incialmente la primera pantalla añadida (home)
pantallas.setCurrentIndex(0)

# Navegar entre pantallas #
historial_pantallas = [home]
posicion = {"valor": 0}
usuario_actual = None # Variable para guardar el usuario que ha iniciado sesion
def navegar(pantalla):

    if usuario_actual is None and pantalla in [cesta, pago, confirmacion, biblioteca]: # Si el usuario no esta conectado se restringen estas paginas y se redirige a login
       pantalla = login

    if pantallas.currentWidget() == pantalla: # Si estamos en la pantalla, no hace nada
        return

    del historial_pantallas[posicion["valor"] + 1:] # Elimina el historial de pantallas posteriores a la posicion actual

    historial_pantallas.append(pantalla) # Añade nueva pantalla al historial

    posicion["valor"] += 1

    if pantalla == biblioteca:
        biblioteca.mostrar_biblioteca(usuario_actual["id_usuario"]) # Mostramos los videojuegos adquiridos por el usuario

    pantallas.setCurrentWidget(pantalla) # Mostramos la pantalla

    
# Metodo para conectar la tarjeta seleccionada con la pantalla detalle
def abrir_detalle(id_videojuego):


    detalle.mostrar_videojuego(id_videojuego)

    navegar(detalle)

catalogo.abrir_detalle = abrir_detalle #Asignamos al catalogo la funcion para abrir el detalle

# Metodo para guardar el usuario que ha iniciado sesion
def guardar_sesion(usuario):

    global usuario_actual 

    usuario_actual = {  # Guardamos los datos del usuario en un diccionario
        "id_usuario": usuario["id_usuario"],
        "nombre": usuario["nombre"],
        "correo_electronico": usuario["correo_electronico"]
    }

    for pantalla in [home, catalogo, cesta, detalle, pago, confirmacion, login, registro, biblioteca]:


        pantalla.actualizar_cabecera(usuario_actual)

    navegar(home)

for pantalla in [home, catalogo, cesta, detalle, pago, confirmacion, login, registro, biblioteca]: # Recorremos todas las pantallas y aplicamos la navegacion del desplegable a biblioteca
    pantalla.accion_biblioteca.triggered.connect(
        lambda checked=False: navegar(biblioteca)
        )

# Metodo para cerrar sesion
def cerrar_sesion():

    global usuario_actual

    usuario_actual = None # Eliminamos la sesion del usuario

    juegos_cesta.clear() # Vaciamos el diccionario de la cesta
    
    cesta.mostrar_cesta(juegos_cesta) # Actualizamos visualmente la cesta

    for pantalla in [home, catalogo, cesta, detalle, pago, confirmacion, login, registro, biblioteca]:

        pantalla.actualizar_cabecera(usuario_actual)

    navegar(home)

for pantalla in [home, catalogo, cesta, detalle, pago, confirmacion, login, registro, biblioteca]:
    
    pantalla.accion_cerrar_sesion.triggered.connect(
        cerrar_sesion
    )

# Metodo para añadir juegos a la cesta
juegos_cesta = {} # Diccionario que guarda el ID del videojuego y de la edicion
def añadir_a_cesta(id_videojuego, id_edicion):

    if usuario_actual is None: # Si no hay usuario conectado, redirigir a login
        navegar(login)
        return

    videojuegos_adquiridos = obtener_biblioteca(usuario_actual["id_usuario"]) #Recuperamos los videojuegos adquiridos por el usuario
    
    for videojuego in videojuegos_adquiridos: # Comprobamos si el usuario ya tiene el videojuego

        if videojuego["id_videojuego"] == id_videojuego:
            QMessageBox.warning(detalle, "Videojuego adquirido", "Ya tienes este videojuego en tu biblioteca")
            return
        
    if id_videojuego in juegos_cesta: # Comprobamos si hay videojuego en la cesta
        return

    juegos_cesta[id_videojuego] = id_edicion # Guardamos el videojuego con su edicion seleccionada

    cesta.mostrar_cesta(juegos_cesta) # Llamamos al metodo mostrar_cesta

    navegar(cesta)

# Metodo para tramitar compra
def tramitar_compra():

    if not juegos_cesta: # Comprobamos si la cesta esta vacia
        QMessageBox.warning(cesta, "Error", "La cesta está vacia")
        return

    pago.actualizar_total(cesta.total) # Actualizamos el importe de la pantalla pago

    navegar(pago) # Navegamos a pantalla pago

# Funcion para finalizar la compra
def finalizar_compra():

    # Comprobamos que hay un usuario conectado
    if usuario_actual is None:
        navegar(login)
        return

    # Comprobamos que la cesta no está vacía
    if not juegos_cesta:
        QMessageBox.warning(pago, "Error", "La cesta está vacía")
        return

    # Comprobamos que los datos del formulario son correctos
    if pago.procesar_pago():

        # Recuperamos el id del usuario
        id_usuario = usuario_actual["id_usuario"]

        # Recuperamos los videojuegos adquiridos por el usuario
        videojuegos_adquiridos = obtener_biblioteca(id_usuario)

        # Comprobamos si alguno de los videojuegos de la cesta ya está adquirido
        for videojuego in videojuegos_adquiridos:

            if videojuego["id_videojuego"] in juegos_cesta:

                QMessageBox.warning(pago, "Videojuego adquirido", "Ya tienes uno de los videojuegos de la cesta en tu biblioteca")

                return

        # Registramos el pedido en la base de datos
        id_pedido = crear_pedido(id_usuario, cesta.total, juegos_cesta)

        # Vaciamos el diccionario de la cesta
        juegos_cesta.clear()

        # Actualizamos la pantalla de la cesta
        cesta.mostrar_cesta(juegos_cesta)

        # Navegamos a la pantalla de confirmacion
        navegar(confirmacion)


# CONECTAR BOTONES
# Boton para navegar a catalogo completo desde home
home.boton_catalogo.clicked.connect(
    lambda checked=False: navegar(catalogo)
)

# Botones inicio sesion y cesta en home, catalogo y detalle
for pantalla in [home, catalogo, detalle]:

    pantalla.boton_iniciar_sesion.clicked.connect(
        lambda checked=False: navegar(login)
    )

    pantalla.boton_cesta.clicked.connect(
        lambda checked=False: navegar(cesta)
    )

# Boton JustGame titulo Inicio
for pantalla in [home, catalogo, cesta, confirmacion, detalle, biblioteca, login, pago, registro]:

    pantalla.titulo.clicked.connect(
        lambda checked=False: navegar(home)
    )

# Boton para navegar a detalle, desde home o catalogo
for pantalla in [home, catalogo]:

    for tarjeta in pantalla.tarjetas:

        tarjeta.boton_detalle_tarjeta.clicked.connect(
            lambda checked=False, t=tarjeta: abrir_detalle(t.id_videojuego)
        )

# Boton para navegar de cesta a catalogo
cesta.boton_cesta_a_catalogo.clicked.connect(
    lambda checked=False: navegar(catalogo)
)

# Boton para añadir a la cesta el videojuego desde detalle
detalle.boton_añadir_cesta.clicked.connect(
    lambda checked=False: añadir_a_cesta(detalle.id_videojuego, detalle.id_edicion)
)

# Boton para navegar de cesta a compra
cesta.boton_tramitar_compra.clicked.connect(
    tramitar_compra # Hace referencia a la funcion, que ya navega a pago
)

# Boton para ir al formulario de registro desde login
login.link_crear_cuenta.clicked.connect(
    lambda checked=False: navegar(registro)
)

# Boton para redirigir a login cuando te registrar
registro.abrir_login = lambda: navegar(login)

# Boton para volver de registro a login
registro.boton_registro_a_login.clicked.connect(
    lambda checked=False: navegar(login)
)

# Boton para volver de login a catalogo
login.boton_login_a_catalogo.clicked.connect(
    lambda checked=False: navegar(catalogo)
)

# Boton para volver de pago a cesta
pago.boton_pago_a_cesta.clicked.connect(
    lambda checked=False: navegar(cesta)
)

# Boton para volver a catalogo desde confirmacion
confirmacion.boton_confirmacion_a_catalogo.clicked.connect(
    lambda checked=False: navegar(catalogo)
)

# Boton para ir a biblioteca desde confirmacion
confirmacion.boton_confirmacion_a_biblioteca.clicked.connect(
    lambda checked=False: navegar(biblioteca)
)

# Boton para ir a cesta desde confirmacion
confirmacion.boton_cesta.clicked.connect(
    lambda checked=False: navegar(cesta)
)

# Boton para navegar de pago a pantalla de confirmacion
pago.boton_confirmacion_pago.clicked.connect(finalizar_compra)

# Conectamos el inicio de sesion correcto con la gestion de la sesion
login.login_correcto = guardar_sesion


# Creamos la ventana principal
ventana = QMainWindow()
# Introducimos la pantalla base dentro de la ventana principal
ventana.setCentralWidget(pantallas)
ventana.setWindowTitle("JustGame")
ventana.resize(500, 300)
ventana.show()

sys.exit(app.exec())