import os
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QStackedWidget, QHBoxLayout
)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl, Qt, QDateTime
from PyQt5.QtGui import QPixmap

class JitsiApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Videollamada Jitsi")
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)

        # Estilo global de la aplicación
        self.setStyleSheet("""
            QWidget {
                background-color: #0A0F2D; /* Azul oscuro de fondo */
                color: white;
            }
        """)

        # Layout que solo contendrá el StackedWidget
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        self.stacked_widget = QStackedWidget()
        main_layout.addWidget(self.stacked_widget)

        # ======================================================================
        # === INICIO DE LA CONSTRUCCIÓN DE LA PÁGINA DE INICIO (ESTRUCTURA CORRECTA) ===
        # ======================================================================

        # PASO 1: La página de inicio y su layout, que solo servirá para CENTRAR el contenedor principal.
        home_page = QWidget()
        home_layout = QVBoxLayout(home_page)

        # PASO 2: EL "CONTENEDOR PRINCIPAL" que agrupa todo.
        main_container = QWidget()
        main_container.setFixedWidth(683) # Ancho de la tarjeta
        main_container_layout = QVBoxLayout(main_container)
        main_container_layout.setContentsMargins(0, 0, 0, 0)
        main_container_layout.setSpacing(0) # El header y la tarjeta estarán pegados

        # PASO 3: El PRIMER CONTENEDOR VERTICAL (Header).
        # Este es el contenedor con dos elementos horizontales.
        header_container = QWidget()
        header_container.setStyleSheet("background-color: #0A0F2D;") # Mismo fondo que la ventana
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(20, 15, 20, 25) # Padding para el header

        wifi_icon = QLabel()
        script_dir = os.path.dirname(__file__)
        
        kiosk_label = QLabel("Kiosko: KSK123")
        kiosk_label.setStyleSheet("background-color: #E0E0E0; color: #0A0F2D; font-size: 14px; font-weight: bold; padding: 8px 16px; border-radius: 14px;")
        
        wifi_label = QLabel()
        
        header_layout.addWidget(wifi_icon)
        header_layout.addWidget(wifi_label)
        header_layout.addStretch()
        header_layout.addWidget(kiosk_label)

        # PASO 4: El SEGUNDO CONTENEDOR VERTICAL (La "parte gris").
        central_card = QWidget()
        central_card.setFixedHeight(448) # Altura fija
        central_card.setStyleSheet("background-color: #101841; border-radius: 15px;")
        
        content_layout = QVBoxLayout(central_card)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(15)

        # --- Widgets dentro de la tarjeta ---
        content_layout.addStretch()
        icon_label = QLabel()
        icon_label.setFixedSize(90, 90)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet("background-color: #1A2B4C; border-radius: 45px;")
        icon_path = os.path.join(script_dir, "../icons/telefono.png")
        pixmap = QPixmap(icon_path)
        if not pixmap.isNull():
            icon_label.setPixmap(pixmap.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        content_layout.addWidget(icon_label, 0, Qt.AlignCenter)
        content_layout.addSpacing(10)
        title_label = QLabel("Lobby Principal")
        title_label.setStyleSheet("font-size: 48px; font-weight: bold;")
        content_layout.addWidget(title_label, 0, Qt.AlignCenter)
        subtitle_label = QLabel("Piso 1")
        subtitle_label.setStyleSheet("font-size: 20px; color: #AAAAAA;")
        content_layout.addWidget(subtitle_label, 0, Qt.AlignCenter)
        content_layout.addSpacing(20)
        instruction_label = QLabel("Presione el botón para llamar a un operador")
        instruction_label.setStyleSheet("font-size: 18px; color: #DDDDDD;")
        content_layout.addWidget(instruction_label, 0, Qt.AlignCenter)
        content_layout.addSpacing(20)
        
        self.call_button = QPushButton("Llamar operador")
        
        # ============================================================================
        # === ESTA ES LA SOLUCIÓN DEFINITIVA PARA AMBOS ESTADOS DEL BOTÓN ===
        # Se definen los dos estilos en una sola llamada.
        # ============================================================================
        self.call_button.setStyleSheet("""
            QPushButton {
                /* ESTADO NORMAL - BOTÓN VERDE */
                font-size: 24px;
                font-weight: bold;
                padding: 20px 60px;
                border-radius: 10px;
                background-color: #15CD72;
                color: white;
                border: none;
            }
            QPushButton:disabled {
                /* ESTADO DESACTIVADO - BOTÓN OSCURO */
                font-size: 18px;
                font-weight: bold;
                padding: 15px 30px;
                border-radius: 10px;
                background-color: #1A2B4C;
                color: #AAAAAA;
                border: 1px solid #3A4B6C;
            }
        """)
        self.call_button.clicked.connect(self.start_call)
        content_layout.addWidget(self.call_button, 0, Qt.AlignCenter)
        
        # El mensaje de error, inicialmente oculto.
        self.error_label = QLabel("Sin conexión a internet. Verifica la conexión")
        self.error_label.setStyleSheet("font-size: 14px; color: #DC3545;")
        self.error_label.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(self.error_label)
        content_layout.addStretch()

        # PASO 5: Añadir los dos contenedores (header y tarjeta) al CONTENEDOR PRINCIPAL.
        main_container_layout.addWidget(header_container)
        main_container_layout.addWidget(central_card)
        
        # PASO 6: Centrar el CONTENEDOR PRINCIPAL en la página.
        home_layout.addStretch(1)
        home_layout.addWidget(main_container, 0, Qt.AlignCenter)
        home_layout.addStretch(1)
        
        # Añadir el pie de página opcional fuera del contenedor principal
        footer_label = QPushButton("← Volver al menú principal")
        footer_label.setStyleSheet("background-color: transparent; border: none; color: #AAAAAA; font-size: 16px;")
        home_layout.addWidget(footer_label, 0, Qt.AlignCenter)

        # PASO 7: Añadir la página terminada al StackedWidget.
        self.stacked_widget.addWidget(home_page)

        # === FIN DE LA CONSTRUCCIÓN DE LA PÁGINA DE INICIO ===

        # === PÁGINA DEL NAVEGADOR (índice 1) ===
        self.browser = QWebEngineView()
        self.stacked_widget.addWidget(self.browser)
        
        # Guardar referencias a los widgets que cambiarán
        self.wifi_icon = wifi_icon
        self.wifi_label = wifi_label

        # Iniciar en la página de inicio y configurar el estado inicial
        self.stacked_widget.setCurrentIndex(0)
        self.set_connection_status(False) # <--- CAMBIA A 'True' PARA VER EL ESTADO CONECTADO

    def set_connection_status(self, connected):
        """Función para cambiar entre los dos estados visuales."""
        script_dir = os.path.dirname(__file__)
        if connected:
            # ESTADO CONECTADO
            icon_path = os.path.join(script_dir, "icons/wifiverdecontorno.png")
            self.wifi_label.setText("Conectado")
            self.wifi_label.setStyleSheet("font-size: 16px; color: #15CD72; font-weight: bold;")
            self.call_button.setEnabled(True)
            self.error_label.setVisible(False)
        else:
            # ESTADO SIN CONEXIÓN
            icon_path = os.path.join(script_dir, "icons/wifi_sin_conexion.png")
            self.wifi_label.setText("Sin conexión")
            self.wifi_label.setStyleSheet("font-size: 16px; color: #DC3545; font-weight: bold;")
            self.call_button.setEnabled(False)
            self.error_label.setVisible(True)
            
        pixmap = QPixmap(icon_path)
        if not pixmap.isNull():
            self.wifi_icon.setPixmap(pixmap.scaled(24, 24, Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def contact_support(self):
        nombre = "Tablet Usuario"
        sala_soporte = "soporte-baloa-" + QDateTime.currentDateTime().toString("yyyyMMddhhmmss")
        url = (f"https://meet.jit.si/{sala_soporte}#userInfo.displayName=\"{nombre}\"&config.prejoinPageEnabled=false&config.startWithAudioMuted=false&config.startWithVideoMuted=false&interfaceConfig.APP_NAME=JitsiApp")
        self.browser.setUrl(QUrl(url))
        self.stacked_widget.setCurrentIndex(1)
        self.setup_jitsi_listener(sala_soporte)

    def start_call(self):
        nombre = "Tablet Usuario"
        sala = "b34bc970d6456c0f0b4b6764217ccb682ea"
        url = (f"https://meet.jit.si/{sala}#userInfo.displayName=\"{nombre}\"&config.prejoinPageEnabled=false&config.startWithAudioMuted=false&config.startWithVideoMuted=false&interfaceConfig.APP_NAME=JitsiApp")
        self.browser.setUrl(QUrl(url))
        self.stacked_widget.setCurrentIndex(1)
        self.setup_jitsi_listener(sala)

    def setup_jitsi_listener(self, sala):
        js = (f"const api = new JitsiMeetExternalAPI(\"meet.jit.si\", {{roomName: \"{sala}\", parentNode: document.querySelector('body')}}); api.on('videoConferenceLeft', () => {{window.location.href = \"app://hangup\";}});")
        self.browser.page().runJavaScript(js)
        self.browser.urlChanged.connect(self.handle_url_change)

    def handle_url_change(self, url):
        if url.toString().startswith("app://hangup"):
            self.stacked_widget.setCurrentIndex(0)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = JitsiApp()
    ventana.showFullScreen()
    sys.exit(app.exec_())