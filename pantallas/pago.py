from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QWidget, QPushButton, QLineEdit, QVBoxLayout, QMessageBox
from pantallas.base import PantallaBase
from database import crear_pedido
from datetime import datetime


class PantallaPago(PantallaBase):

    def __init__(self):
        super().__init__()

        # Boton para volver a la cesta
        self.boton_pago_a_cesta = QPushButton("← Volver a la cesta")
        self.boton_pago_a_cesta.setObjectName("boton_pago_a_cesta")
        self.boton_pago_a_cesta.setFixedSize(190, 40)
        self.boton_pago_a_cesta.setCursor(Qt.CursorShape.PointingHandCursor)
        
        self.layout_contenido.addWidget(
            self.boton_pago_a_cesta,
            alignment=Qt.AlignmentFlag.AlignLeft
        )
        
        self.layout_contenido.setSpacing(20)
        self.layout_contenido.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Titulo del formulario de pago
        self.titulo_contenedor_formulario_pago = QLabel("Datos de la tarjeta")
        self.titulo_contenedor_formulario_pago.setObjectName("titulo_contenedor_formulario_pago")
        
        # Contenedor formulario registro
        self.contenedor_formulario_pago = QWidget()
        self.contenedor_formulario_pago.setFixedSize(450, 520)
        self.contenedor_formulario_pago.setObjectName("contenedor_formulario_pago")
        self.contenedor_formulario_pago.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground, True
        )
        
        self.layout_contenedor_formulario_pago = QVBoxLayout(
            self.contenedor_formulario_pago
        )
        
        self.layout_contenedor_formulario_pago.setContentsMargins(40, 35, 40, 35)
        self.layout_contenedor_formulario_pago.setSpacing(16)
        
        self.layout_contenedor_formulario_pago.addWidget(
            self.titulo_contenedor_formulario_pago,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # Campo titular de la tarejta
        self.titular_tarjeta_formulario_pago = QLineEdit()
        self.titular_tarjeta_formulario_pago.setPlaceholderText("Nombre titular de la tarjeta")
        self.titular_tarjeta_formulario_pago.setObjectName("titular_tarjeta_formulario_pago")
        self.titular_tarjeta_formulario_pago.setFixedHeight(45)
        
        # Campo numero tarjeta
        self.numero_tarjeta_formulario_pago = QLineEdit()
        self.numero_tarjeta_formulario_pago.setPlaceholderText("0123456789101234")
        self.numero_tarjeta_formulario_pago.setObjectName("numero_tarjeta_formulario_pago")
        self.numero_tarjeta_formulario_pago.setFixedHeight(45)
        
        # Campo fecha de caducidad tarjeta
        self.fecha_tarjeta_formulario_pago = QLineEdit()
        self.fecha_tarjeta_formulario_pago.setPlaceholderText("12/26")
        self.fecha_tarjeta_formulario_pago.setObjectName("fecha_tarjeta_formulario_pago")
        self.fecha_tarjeta_formulario_pago.setFixedHeight(45)
        
        # Campo CVV
        self.cvv_formulario_pago = QLineEdit()
        self.cvv_formulario_pago.setPlaceholderText("CVV")
        self.cvv_formulario_pago.setObjectName("cvv_formulario_pago")
        self.cvv_formulario_pago.setFixedHeight(45)

        self.total_formulario_pago = QLabel("Total: 0.00")
        self.total_formulario_pago.setObjectName("total_formulario_pago")
        
        
        # Añadimos los campos al formulario
        self.layout_contenedor_formulario_pago.addWidget(
            self.titular_tarjeta_formulario_pago
        )

        self.layout_contenedor_formulario_pago.addWidget(
            self.numero_tarjeta_formulario_pago
        )
        
        self.layout_contenedor_formulario_pago.addWidget(
            self.fecha_tarjeta_formulario_pago
        )
        
        self.layout_contenedor_formulario_pago.addWidget(
            self.cvv_formulario_pago
        )

        self.layout_contenedor_formulario_pago.addWidget(
            self.total_formulario_pago
        )
        
        # Espacio antes del boton
        self.layout_contenedor_formulario_pago.addSpacing(10)
        
        # Boton confirmacion pago
        self.boton_confirmacion_pago = QPushButton("Pagar")
        self.boton_confirmacion_pago.setObjectName("boton_confirmacion_pago")
        self.boton_confirmacion_pago.setFixedHeight(45)
        self.boton_confirmacion_pago.setCursor(Qt.CursorShape.PointingHandCursor)
        #self.boton_confirmacion_pago.clicked.connect(
            #self.procesar_pago # Conectamos el boton al metodo procesar pago
        #)
        
        self.layout_contenedor_formulario_pago.addWidget(self.boton_confirmacion_pago)
        
        self.layout_contenido.addWidget(
            self.contenedor_formulario_pago,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

    def procesar_pago(self): # Metodo para procesar el pago

        nombre_titular = self.titular_tarjeta_formulario_pago.text().strip()
        numero_tarjeta = self.numero_tarjeta_formulario_pago.text().strip()
        fecha_caducidad = self.fecha_tarjeta_formulario_pago.text().strip()
        cvv = self.cvv_formulario_pago.text().strip()

        if not nombre_titular or not numero_tarjeta or not fecha_caducidad or not cvv: # Validar si hay campos vacios
            QMessageBox.warning(self, "Error", "Debes rellenar todos los campos")
            return False
        
        if len(numero_tarjeta) != 16 or not numero_tarjeta.isdigit(): # Validar si num tarjeta son digitos y son 16 exactos
            QMessageBox.warning(self, "Error", "Número de tarjeta no valido")
            return False

        if len(cvv) != 3 or not cvv.isdigit(): # Validar si son 3 digitos exactos
            QMessageBox.warning(self, "Error", "CVV no válido")
            return False

        if len(fecha_caducidad) != 5 or fecha_caducidad[2] != "/": # Validar si son exactamente 5 caracteres y "/" en la tercera posicion
            QMessageBox.warning(self, "Error", "Fecha no válida")
            return False


        partes = fecha_caducidad.split("/") # Separamos el mes y el año para poder comprobar que es numerico
        mes = partes[0]
        anio = partes[1]

        if not mes.isdigit() or not anio.isdigit(): # Validar si el mes y el año son digitos
            QMessageBox.warning(self, "Error", "Fecha no válida")
            return False

        mes = int(mes)
        anio = int(anio)

        if mes < 1 or mes > 12: # Validar que el mes sea de 1-12
            QMessageBox.warning(self, "Error", "Mes no válido")
            return False

        fecha_actual = datetime.now() # Obtenemos la fecha actual

        mes_actual = fecha_actual.month
        anio_actual = fecha_actual.year % 100

        if anio < anio_actual or (anio == anio_actual and mes < mes_actual): # Validar si la tarjeta esta caducada
            QMessageBox.warning(self, "Error", "La tarjeta está caducada")
            return False

        return True

    def actualizar_total(self, total): # Metodo para actualizar total

        self.total_formulario_pago.setText(f"Total: {total:.2f} €")
        
        


        



        