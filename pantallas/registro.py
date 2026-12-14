from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QWidget, QPushButton, QLineEdit, QVBoxLayout, QMessageBox
from pantallas.base import PantallaBase
from database import obtener_usuario, registrar_usuario


class PantallaRegistro(PantallaBase):

    def __init__(self):
        super().__init__()

        self.abrir_login = None #Funcion para redirigir a login

        # Boton para volver al login
        self.boton_registro_a_login = QPushButton("← Volver a login")
        self.boton_registro_a_login.setObjectName("boton_registro_a_login")
        self.boton_registro_a_login.setFixedSize(190, 40)
        self.boton_registro_a_login.setCursor(Qt.CursorShape.PointingHandCursor)

        self.layout_contenido.addWidget(
            self.boton_registro_a_login,
            alignment=Qt.AlignmentFlag.AlignLeft
        )

        self.layout_contenido.setSpacing(20)
        self.layout_contenido.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Titulo del formulario de registro
        self.titulo_contenedor_formulario_registro = QLabel("Registro")
        self.titulo_contenedor_formulario_registro.setObjectName("titulo_contenedor_formulario_registro")

        # Contenedor formulario registro
        self.contenedor_formulario_registro = QWidget()
        self.contenedor_formulario_registro.setFixedSize(450, 460)
        self.contenedor_formulario_registro.setObjectName("contenedor_formulario_registro")
        self.contenedor_formulario_registro.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground, True
        )

        self.layout_contenedor_formulario_registro = QVBoxLayout(
            self.contenedor_formulario_registro
        )

        self.layout_contenedor_formulario_registro.setContentsMargins(40, 35, 40, 35)
        self.layout_contenedor_formulario_registro.setSpacing(16)

        self.layout_contenedor_formulario_registro.addWidget(
            self.titulo_contenedor_formulario_registro,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # Campo nombre
        self.nombre_formulario_registro = QLineEdit()
        self.nombre_formulario_registro.setPlaceholderText("Nombre")
        self.nombre_formulario_registro.setObjectName("nombre_formulario_registro")
        self.nombre_formulario_registro.setFixedHeight(45)

        # Campo apellidos
        self.apellidos_formulario_registro = QLineEdit()
        self.apellidos_formulario_registro.setPlaceholderText("Apellidos")
        self.apellidos_formulario_registro.setObjectName("apellidos_formulario_registro")
        self.apellidos_formulario_registro.setFixedHeight(45)

        # Campo correo electronico
        self.correo_electronico_formulario_registro = QLineEdit()
        self.correo_electronico_formulario_registro.setPlaceholderText("Correo electrónico")
        self.correo_electronico_formulario_registro.setObjectName("correo_electronico_formulario_registro")
        self.correo_electronico_formulario_registro.setFixedHeight(45)

        # Campo contraseña
        self.contraseña_formulario_registro = QLineEdit()
        self.contraseña_formulario_registro.setPlaceholderText("Contraseña")
        self.contraseña_formulario_registro.setObjectName("contrasena_formulario_registro")
        self.contraseña_formulario_registro.setFixedHeight(45)
        self.contraseña_formulario_registro.setEchoMode(QLineEdit.EchoMode.Password)

        # Añadimos los campos al formulario
        self.layout_contenedor_formulario_registro.addWidget(
            self.nombre_formulario_registro
        )

        self.layout_contenedor_formulario_registro.addWidget(
            self.apellidos_formulario_registro
        )

        self.layout_contenedor_formulario_registro.addWidget(
            self.correo_electronico_formulario_registro
        )

        self.layout_contenedor_formulario_registro.addWidget(
            self.contraseña_formulario_registro
        )

        # Espacio visual antes del boton
        self.layout_contenedor_formulario_registro.addSpacing(10)

        # Boton registro
        self.boton_registro = QPushButton("Registrarse")
        self.boton_registro.setObjectName("boton_registro")
        self.boton_registro.setFixedHeight(45)
        self.boton_registro.setCursor(Qt.CursorShape.PointingHandCursor)
        self.boton_registro.clicked.connect(
            self.registrar_usuario
        )

        self.layout_contenedor_formulario_registro.addWidget(self.boton_registro)

        self.layout_contenido.addWidget(
            self.contenedor_formulario_registro,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

    # METODO PARA REGISTRAR USUARIO, SACANDO TODOS LOS DATOS DEL FORMULARIO
    def registrar_usuario(self):

        nombre_registro = self.nombre_formulario_registro.text().strip()
        apellidos_registro = self.apellidos_formulario_registro.text().strip()
        correo_electronico_registro = self.correo_electronico_formulario_registro.text().strip()
        contraseña_registro = self.contraseña_formulario_registro.text() 

        if not nombre_registro or not apellidos_registro or not correo_electronico_registro or not contraseña_registro: # Condicion para obligar a añadir todos los campos del formulario
            QMessageBox.warning(self, "Error de registro", "Debes rellenar todos los campos")
            return

        if "@" not in correo_electronico_registro or "." not in correo_electronico_registro: # Condicion para comprobar si el correo lleva @ y .
            QMessageBox.warning(self, "Error de registro", "El correo debe contener @ y .")
            return

        if len(contraseña_registro) < 8: # Condicion para comprobar si la contraseña contiene almenos de 8 caracteres
            QMessageBox.warning(self, "Error de registro", "La contraseña debe contener al menos 8 caracteres")
            return

        correo_electronico = obtener_usuario(correo_electronico_registro) # Variale para guardar el correo electronico del formulario, llamando a la funcion de la BBDD
        if correo_electronico is not None: # Si el correo existe...
            QMessageBox.warning(self, "Error de registro", "Este correo electrónico ya existe")
            return

        registrar_usuario(nombre_registro, apellidos_registro, correo_electronico_registro, contraseña_registro) # Llamamos a la funcion registrar_usuraio de la BBDD pasando las variables del formulario
        QMessageBox.information(self, "Registro completado", "Usuario creado correctamente") # Mensaje informativo
        self.abrir_login() #Redirigimos a login despues de completar el registro

    

    




    
