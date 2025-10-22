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
        wifi_icon_path = os.path.join(script_dir, "icons/wifiverdecontorno.png")
        wifi_pixmap = QPixmap(wifi_icon_path)
        if not wifi_pixmap.isNull():
            wifi_icon.setPixmap(wifi_pixmap.scaled(24, 24, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        
        wifi_label = QLabel("Conectado")
        wifi_label.setStyleSheet("font-size: 16px; color: #15CD72; font-weight: bold;")
        
        kiosk_label = QLabel("Kiosko: KSK123")
        kiosk_label.setStyleSheet("background-color: #E0E0E0; color: #0A0F2D; font-size: 14px; font-weight: bold; padding: 8px 16px; border-radius: 14px;")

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

        # --- Widgets dentro de la tarjeta (sin cambios) ---
        content_layout.addStretch()
        icon_label = QLabel()
        icon_label.setFixedSize(90, 90)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet("background-color: #1A2B4C; border-radius: 45px;")
        icon_path = os.path.join(script_dir, "icons/telefono.png")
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
        self.call_button.setStyleSheet("font-size: 24px; font-weight: bold; padding: 20px; border-radius: 10px; background-color: #15CD72; color: white; border: none;")
        self.call_button.clicked.connect(self.start_call)
        content_layout.addWidget(self.call_button, 0, Qt.AlignCenter)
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

        # Iniciar en la página de inicio
        self.stacked_widget.setCurrentIndex(0)

    def contact_support(self):
        nombre = "Tablet Usuario"
        sala_soporte = "soporte-baloa-" + QDateTime.currentDateTime().toString("yyyyMMddhhmmss")
        url = (f"https://meet.jit.si/{sala_soporte}#userInfo.displayName=\"{nombre}\"&config.prejoinPageEnabled=false&config.startWithAudioMuted=false&config.startWithVideoMuted=false&interfaceConfig.APP_NAME=JitsiApp")
        self.browser.setUrl(QUrl(url))
        self.stacked_widget.setCurrentIndex(1)
        self.setup_jitsi_listener(sala_soporte)

    def start_call(self):
        nombre = "Tablet Usuario"
        sala = "b34bc927bd970d6456c0f0b4b6764217ccb682ea"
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