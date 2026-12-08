import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget

from pantallas.home import PantallaHome
from pantallas.catalogo import PantallaCatalogo
from pantallas.detalle import PantallaDetalle
from pantallas.cesta import PantallaCesta
from pantallas.login import PantallaLogin
from pantallas.registro import PantallaRegistro
from pantallas.pago import PantallaPago
from pantallas.confirmacion import PantallaConfirmacion
from pantallas.biblioteca import PantallaBiblioteca

from database import crear_tabla, introducir_videojuegos

# Inicio de la aplicación
app = QApplication(sys.argv)


# Creamos las tablas de la base de datos
crear_tabla()
# Introducimos los videojuegos iniciales
introducir_videojuegos()


# Configuracion QSS
fichero_estilos = open("estilos/imagenes/estilo.qss", "r")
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
def navegar(pantalla):

    if pantallas.currentWidget() == pantalla: # Si estamos en la pantalla, no hace nada
        return

    del historial_pantallas[posicion["valor"] + 1:] # Elimina el historial de pantallas posteriores a la posicion actual

    historial_pantallas.append(pantalla) # Añade nueva pantalla al historial

    posicion["valor"] += 1

    pantallas.setCurrentWidget(pantalla) # Mostramos la pantalla


# Creamos la ventana principal
ventana = QMainWindow()
# Introducimos la pantalla base dentro de la ventana principal
ventana.setCentralWidget(pantallas)
ventana.setWindowTitle("JustGame")
ventana.resize(500, 300)
ventana.show()

sys.exit(app.exec())