import os
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QStackedWidget, QHBoxLayout, QGraphicsOpacityEffect
)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl, Qt, QDateTime, QTimer, QPropertyAnimation, pyqtProperty, QRectF
from PyQt5.QtGui import QPixmap, QMovie, QPainter, QColor, QPen

# =============================================================
# === LIBRERÍA DEL SPINNER PERSONALIZADO ===
# =============================================================
class SpinnerWidget(QWidget):
    """ Un widget que dibuja un spinner animado. """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(60, 60)
        self._angle = 0

        self.animation = QPropertyAnimation(self, b'angle', self)
        self.animation.setStartValue(0)
        self.animation.setEndValue(360)
        self.animation.setLoopCount(-1)  # Loop infinito
        self.animation.setDuration(1200) # Duración de una rotación en ms

    @pyqtProperty(int)
    def angle(self):
        return self._angle

    @angle.setter
    def angle(self, value):
        self._angle = value
        self.update()  # Llama a paintEvent para redibujar

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        pen = QPen()
        pen.setWidth(6)
        # --- Color del spinner ---
        pen.setColor(QColor(77, 130, 214)) # Un azul que coincide con la imagen
        painter.setPen(pen)
        
        rect = QRectF(
            self.rect().x() + pen.width() / 2,
            self.rect().y() + pen.width() / 2,
            self.rect().width() - pen.width(),
            self.rect().height() - pen.width()
        )
        
        start_angle = self._angle * 16
        span_angle = 90 * 16 # Longitud del arco
        
        painter.drawArc(rect, start_angle, span_angle)

    def startAnimation(self):
        self.animation.start()

    def stopAnimation(self):
        self.animation.stop()


# =============================================================
# === CLASE PRINCIPAL DE LA APLICACIÓN ===
# =============================================================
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

        # PASO 1: La página de inicio y su layout.
        home_page = QWidget()
        home_layout = QVBoxLayout(home_page)

        # PASO 2: EL "CONTENEDOR PRINCIPAL" que agrupa todo.
        main_container = QWidget()
        main_container.setFixedWidth(683)
        main_container_layout = QVBoxLayout(main_container)
        main_container_layout.setContentsMargins(0, 0, 0, 0)
        main_container_layout.setSpacing(0)

        # PASO 3: El PRIMER CONTENEDOR VERTICAL (Header).
        header_container = QWidget()
        header_container.setStyleSheet("background-color: #0A0F2D;")
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(20, 15, 20, 25)

        script_dir = os.path.dirname(__file__)
        
        wifi_icon = QLabel()
        wifi_icon_path = os.path.join(script_dir, "../icons/wifiverdecontorno.png")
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
        central_card.setFixedHeight(448)
        central_card.setStyleSheet("background-color: #101841; border-radius: 15px;")
        
        content_layout = QVBoxLayout(central_card)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(15)

        # --- Ensamblar la vista "Conectando..." ---
        content_layout.addStretch()

        icon_label_connecting = QLabel()
        icon_label_connecting.setFixedSize(90, 90)
        icon_label_connecting.setAlignment(Qt.AlignCenter)
        icon_label_connecting.setStyleSheet("background-color: #1A2B4C; border-radius: 45px;")
        icon_path = os.path.join(script_dir, "../icons/telefono.png") # Asegúrate de tener esta imagen
        pixmap = QPixmap(icon_path)
        if not pixmap.isNull():
            icon_label_connecting.setPixmap(pixmap.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        
        title_label_connecting = QLabel("Lobby Principal")
        title_label_connecting.setStyleSheet("font-size: 48px; font-weight: bold;")
        
        subtitle_label_connecting = QLabel("Piso 1")
        subtitle_label_connecting.setStyleSheet("font-size: 20px; color: #AAAAAA;")
        
        self.loading_spinner = SpinnerWidget(self)
        
        connecting_label = QLabel("Conectando...")
        connecting_label.setStyleSheet("font-size: 22px; font-weight: bold; color: white;")

        self.opacity_effect = QGraphicsOpacityEffect(connecting_label)
        connecting_label.setGraphicsEffect(self.opacity_effect)
        
        self.opacity_animation = QPropertyAnimation(self.opacity_effect, b'opacity')
        self.opacity_animation.setStartValue(1.0)
        self.opacity_animation.setKeyValueAt(0.5, 0.3)
        self.opacity_animation.setEndValue(1.0)
        self.opacity_animation.setDuration(2000)
        self.opacity_animation.setLoopCount(-1)
        
        wait_label = QLabel("Espera mientras te conectamos con un operador")
        wait_label.setStyleSheet("font-size: 18px; color: #AAAAAA;")

        content_layout.addWidget(icon_label_connecting, 0, Qt.AlignCenter)
        content_layout.addSpacing(10)
        content_layout.addWidget(title_label_connecting, 0, Qt.AlignCenter)
        content_layout.addWidget(subtitle_label_connecting, 0, Qt.AlignCenter)
        content_layout.addSpacing(20)
        content_layout.addWidget(self.loading_spinner, 0, Qt.AlignCenter)
        content_layout.addWidget(connecting_label, 0, Qt.AlignCenter)
        content_layout.addWidget(wait_label, 0, Qt.AlignCenter)
        
        content_layout.addStretch()
        
        # PASO 5: Añadir los dos contenedores al CONTENEDOR PRINCIPAL.
        main_container_layout.addWidget(header_container)
        main_container_layout.addWidget(central_card)
        
        # PASO 6: Centrar el CONTENEDOR PRINCIPAL en la página.
        home_layout.addStretch(1)
        home_layout.addWidget(main_container, 0, Qt.AlignCenter)
        home_layout.addStretch(1)
        
        # Añadir el pie de página
        footer_label = QPushButton("← Volver al menú principal")
        footer_label.setStyleSheet("background-color: transparent; border: none; color: #AAAAAA; font-size: 16px;")
        home_layout.addWidget(footer_label, 0, Qt.AlignCenter)

        # PASO 7: Añadir la página terminada al StackedWidget.
        self.stacked_widget.addWidget(home_page)

        # === FIN DE LA CONSTRUCCIÓN DE LA PÁGINA DE INICIO ===

        # === PÁGINA DEL NAVEGADOR (índice 1) ===
        self.browser = QWebEngineView()
        self.stacked_widget.addWidget(self.browser)

        # Iniciar en la página de inicio y comenzar las animaciones
        self.stacked_widget.setCurrentIndex(0)
        self.loading_spinner.startAnimation()
        self.opacity_animation.start()

    def start_call(self):
        """Carga la URL de Jitsi y cambia a la vista del navegador."""
        self.loading_spinner.startAnimation()
        self.opacity_animation.start()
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
            self.loading_spinner.stopAnimation()
            self.opacity_animation.stop()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = JitsiApp()
    ventana.showFullScreen()
    sys.exit(app.exec_())