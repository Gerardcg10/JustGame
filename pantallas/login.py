from pantallas.base import PantallaBase

class PantallaLogin(PantallaBase):

    def __init__(self):
        super().__init__()

        
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QWidget, QPushButton, QLineEdit, QVBoxLayout, QMessageBox
from pantallas.base import PantallaBase
from database import verificar_credenciales


class PantallaLogin(PantallaBase):

    def __init__(self):
        super().__init__()

        self.login_correcto = None # metodo para iniciar sesion

        # Boton para volver a la cesta
        self.boton_login_a_catalogo = QPushButton("← Volver al catálogo")
        self.boton_login_a_catalogo.setObjectName("boton_login_a_cesta")
        self.boton_login_a_catalogo.setFixedSize(190, 40)
        self.boton_login_a_catalogo.setCursor(Qt.CursorShape.PointingHandCursor)

        self.layout_contenido.addWidget(
            self.boton_login_a_catalogo,
            alignment=Qt.AlignmentFlag.AlignLeft
        )

        self.layout_contenido.setSpacing(20)
        self.layout_contenido.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Titulo del formulario
        self.titulo_contenedor_formulario_login = QLabel("Iniciar sesión")
        self.titulo_contenedor_formulario_login.setObjectName("titulo_contenedor_formulario_login")

        # Contenedor formulario
        self.contenedor_formulario_login = QWidget()
        self.contenedor_formulario_login.setFixedSize(450, 420)
        self.contenedor_formulario_login.setObjectName("contenedor_formulario_login")
        self.contenedor_formulario_login.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground, True
        )

        self.layout_contenedor_formulario_login = QVBoxLayout(
            self.contenedor_formulario_login
        )

        self.layout_contenedor_formulario_login.setContentsMargins(40, 35, 40, 35)
        self.layout_contenedor_formulario_login.setSpacing(18)

        self.layout_contenedor_formulario_login.addWidget(
            self.titulo_contenedor_formulario_login,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # Campo correo electronico
        self.correo_electronico_formulario = QLineEdit()
        self.correo_electronico_formulario.setPlaceholderText("Correo electrónico")
        self.correo_electronico_formulario.setObjectName("correo_electronico_formulario")
        self.correo_electronico_formulario.setFixedHeight(45)

        # Campo contraseña
        self.contraseña_formulario = QLineEdit()
        self.contraseña_formulario.setPlaceholderText("Contraseña")
        self.contraseña_formulario.setObjectName("contrasena_formulario")
        self.contraseña_formulario.setFixedHeight(45)
        self.contraseña_formulario.setEchoMode(QLineEdit.EchoMode.Password)

        self.layout_contenedor_formulario_login.addWidget(
            self.correo_electronico_formulario
        )

        self.layout_contenedor_formulario_login.addWidget(
            self.contraseña_formulario
        )

        # Boton iniciar sesion
        self.boton_login = QPushButton("Iniciar sesión")
        self.boton_login.setObjectName("boton_login")
        self.boton_login.setFixedHeight(45)
        self.boton_login.setCursor(Qt.CursorShape.PointingHandCursor)
        self.boton_login.clicked.connect(
            self.iniciar_sesion
        )

        self.layout_contenedor_formulario_login.addWidget(self.boton_login)

        # Texto para crear cuenta
        self.crear_cuenta_login = QLabel("¿No tienes cuenta?")
        self.crear_cuenta_login.setObjectName("crear_cuenta_login")

        # Boton para registrarse
        self.link_crear_cuenta = QPushButton("Regístrate")
        self.link_crear_cuenta.setObjectName("link_crear_cuenta")
        self.link_crear_cuenta.setCursor(Qt.CursorShape.PointingHandCursor)

        self.layout_contenedor_formulario_login.addWidget(
            self.crear_cuenta_login,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.layout_contenedor_formulario_login.addWidget(
            self.link_crear_cuenta,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.layout_contenido.addWidget(
            self.contenedor_formulario_login,
            alignment=Qt.AlignmentFlag.AlignCenter
        )
   
    # Metodo para iniciar sesion
    def iniciar_sesion(self):

        correo_electronico_login = self.correo_electronico_formulario.text().strip() # Recuperamos los datos del formulario
        contraseña_login = self.contraseña_formulario.text()

        if not correo_electronico_login or not contraseña_login: # Si los campos estan vacios...
            QMessageBox.warning(self, "Error al iniciar sesión", "Debes rellenar todos los campos")
            return
        
        usuario = verificar_credenciales(correo_electronico_login, contraseña_login) # Comprobamos las credenciales del usuario en la bbdd

        if usuario is None: # Si el usuario no existe...
            QMessageBox.warning(self,"Error al iniciar sesión", "El correo o la contraseña son incorrectos")
            return

        self.login_correcto(usuario) # Llamamos el metodo para iniciar sesion

        
