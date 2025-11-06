from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QTextEdit,
    QVBoxLayout,
    QWidget,
    QHBoxLayout,
    QFrame,
    QPushButton as QButton,
)

from PySide6.QtGui import QShortcut, QKeySequence
from PySide6.QtCore import Qt

# Importo las funciones del archivo de lógica
from controller.logica import holaMundo, conectarAdb, actualizarMensaje, mandarMensaje


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Configuración básica de la ventana
        self.setWindowTitle("Mensaje local")
        self.setGeometry(100, 100, 800, 600)

        # Conecto el ADB al iniciar
        self.conectarAdb()

        # ---- CONTENEDOR PRINCIPAL ----
        container = QWidget()
        self.setCentralWidget(container)

        # Layout principal vertical
        self.layoutLider = QVBoxLayout()
        container.setLayout(self.layoutLider)

        # ---- SECCIÓN DE TEXTO (MENSAJES MOSTRADOS) ----
        self.texto = QTextEdit(self)
        self.texto.setReadOnly(True)

        # Layout para la vista del texto
        self.textoVista = QVBoxLayout()
        frame80 = QFrame()
        frame80.setLayout(self.textoVista)
        frame80.setMinimumHeight(200)

        # Agrego el cuadro de texto al layout
        self.textoVista.addWidget(self.texto)
        self.layoutLider.addLayout(self.textoVista)

        # Abro el archivo de chat
        self.abrirTxt("/home/idksa_script/Documentos/.mensajesLocales/chat.txt")

        # ---- SECCIÓN DE INGRESAR MENSAJE ----
        self.textoIngresar = QHBoxLayout()
        frame20 = QFrame()
        frame20.setLayout(self.textoIngresar)
        frame20.setMinimumHeight(100)

        # Layout donde se escribirá el mensaje
        self.layoutMensaje = QVBoxLayout()
        frame280 = QFrame()
        frame280.setLayout(self.layoutMensaje)
        frame280.setMinimumHeight(100)

        # Campo de texto para escribir mensajes
        self.textoMensaje = QTextEdit(self)
        self.textoIngresar.addWidget(self.textoMensaje)

        # ---- BOTONES ----
        self.layoutBoton = QVBoxLayout()
        frame220boton = QFrame()
        frame220boton.setLayout(self.layoutBoton)
        frame220boton.setMinimumHeight(100)

        # Botón para enviar mensaje
        self.enviarBoton = QButton("Enviar", self)
        self.enviarBoton.clicked.connect(self.verMensaje)
        self.enviarBoton.clicked.connect(lambda: self.abrirTxt("/home/idksa_script/Documentos/.mensajesLocales/chat.txt"))

        #atajo de teclado para enviar los mensajes con Enter
        self.atajoEnter = QShortcut(QKeySequence("Ctrl+Return"), self)
        self.atajoEnter.activated.connect(self.verMensaje)
        self.atajoEnter.activated.connect(lambda: self.abrirTxt("/home/idksa_script/Documentos/.mensajesLocales/chat.txt"))

        # Botón para actualizar
        self.actualizarBoton = QButton("Actualizar", self)
        self.actualizarBoton.clicked.connect(self.actualizarMensaje)
        self.actualizarBoton.clicked.connect(lambda: self.abrirTxt("/home/idksa_script/Documentos/.mensajesLocales/chat.txt"))

        #atajo de teclado para actualizar con f5
        self.atajoF5 = QShortcut(QKeySequence("F5"),self)
        self.atajoF5.activated.connect(self.actualizarMensaje)

        # Agrego los botones al layout
        self.layoutBoton.addWidget(self.enviarBoton)
        self.layoutBoton.addWidget(self.actualizarBoton)

        # ---- AGREGO TODO AL LAYOUT PRINCIPAL ----
        self.textoIngresar.addWidget(frame280)
        self.textoIngresar.addWidget(frame220boton)

        self.layoutLider.addWidget(frame80, 8)
        self.layoutLider.addWidget(frame20, 2)

    # ---- FUNCIONES ----
    def abrirTxt(self, ruta):
        """Abre un archivo de texto y muestra su contenido en el cuadro principal."""
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                contenido = archivo.read()
                self.texto.setPlainText(contenido)
        except Exception as e:
            self.texto.setPlainText(f"Error al abrir el archivo: {e}")
 
    def verMensaje(self):
        """Función para cuando presiono el botón d"""
        mensaje = self.textoMensaje.toPlainText()
        mandarMensaje(mensaje)
        self.textoMensaje.clear()

    def conectarAdb(self):
        """Llamo a la función que conecta el ADB."""
        conectarAdb()

    def actualizarMensaje(self):
        """Actualiza el área de texto con los mensajes más recientes."""
        actualizarMensaje()


# ---- EJECUCIÓN DE LA APP ----
app = QApplication([])
window = MainWindow()
window.show()
app.exec()

