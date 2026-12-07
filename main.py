import sys
from PySide6.QtWidgets import QApplication, QWidget

# Creamos la aplicación
app = QApplication(sys.argv)

# Creamos una ventana de prueba
ventana = QWidget()
ventana.setWindowTitle("JustGame")
ventana.resize(1000, 700)

# Mostramos la ventana
ventana.show()

# Mantenemos la aplicación en ejecución
sys.exit(app.exec())