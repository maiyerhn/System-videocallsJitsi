import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QHBoxLayout
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QPixmap

# --- Constantes de Estilo (sin cambios) ---
COLOR_BACKGROUND = "#192A56"
COLOR_CARD_BACKGROUND = "#273C75"
COLOR_TEXT_PRIMARY = "#FFFFFF"
COLOR_TEXT_SECONDARY = "#B2BEC3"
COLOR_ACCENT = "#44BD32"
COLOR_BUTTON_RED = "#D63031"
COLOR_KIOSK_BG = "#4A65A0"

# --- Ruta base robusta (sin cambios) ---
# Se asume que la estructura de carpetas es la misma
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class CallView(QWidget):
    """
    Widget que representa la pantalla de una llamada activa.
    Refactorizado desde OnHoldView para ser más genérico.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()

    def _setup_ui(self):
        self.setStyleSheet(f"background-color: {COLOR_BACKGROUND};")
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(50, 30, 50, 30)
        main_layout.setSpacing(20)

        main_layout.addLayout(self._create_top_bar())
        main_layout.addWidget(self._create_central_card(), 1)
        main_layout.addWidget(self._create_bottom_link(), alignment=Qt.AlignCenter)
    
    def _create_central_card(self):
        card = QWidget()
        card.setStyleSheet(f"background-color: {COLOR_CARD_BACKGROUND}; border-radius: 15px;")
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(40, 30, 40, 30)
        card_layout.setSpacing(20)

        card_layout.addLayout(self._create_caller_info())
        
        # --- CAMBIO PRINCIPAL ---
        # Llamamos al nuevo método que crea un contenedor vacío.
        video_placeholder = self._create_video_placeholder_widget()
        card_layout.addWidget(video_placeholder, 1) # El '1' asegura que ocupe el espacio disponible.

        end_call_button = QPushButton("Finalizar llamada")
        end_call_button.setFixedHeight(55)
        end_call_button.setCursor(Qt.PointingHandCursor)
        end_call_button.setStyleSheet(f"""
            background-color: {COLOR_BUTTON_RED}; color: {COLOR_TEXT_PRIMARY};
            font-size: 18px; font-weight: bold; border-radius: 8px; border: none;
        """)
        card_layout.addWidget(end_call_button)
        
        return card

    def _create_video_placeholder_widget(self):
        """
        Crea el panel central que servirá como contenedor para el video.
        Este método ha sido simplificado para solo generar el contenedor estilizado,
        eliminando todo el contenido de "llamada en espera".
        """
        container = QWidget()
        # Mantenemos el borde para delimitar visualmente el área del video.
        container.setStyleSheet(f"""
            border: 1px solid {COLOR_TEXT_SECONDARY};
            border-radius: 8px;
        """)

        # El contenedor se devuelve vacío, listo para recibir otros widgets (como un stream de video).
        return container

    # --- Métodos auxiliares sin cambios ---
    def _create_top_bar(self):
        layout = QHBoxLayout()
        status_label = QLabel(f"● Conectado") 
        status_label.setStyleSheet(f"color: {COLOR_ACCENT}; font-size: 16px; font-weight: bold;")
        kiosk_label = QLabel("Kiosko: KSK123")
        kiosk_label.setStyleSheet(f"""
            background-color: {COLOR_KIOSK_BG}; color: {COLOR_TEXT_PRIMARY};
            padding: 8px 16px; border-radius: 15px; font-size: 14px; font-weight: bold;
        """)
        layout.addWidget(status_label); layout.addStretch(); layout.addWidget(kiosk_label)
        return layout

    def _create_caller_info(self):
        layout = QHBoxLayout()
        icon_container = QLabel()
        icon_container.setFixedSize(50, 50)
        icon_container.setStyleSheet(f"background-color: {COLOR_BACKGROUND}; border-radius: 25px;")
        icon_layout = QHBoxLayout(icon_container); icon_layout.setContentsMargins(0,0,0,0); icon_layout.setAlignment(Qt.AlignCenter)
        icon_label = QLabel()
        # Asegúrate de que la ruta al icono sea correcta o usa el dummy para pruebas.
        icon_path = os.path.join(BASE_DIR, "../icons/llamada-telefonica.png") 
        pixmap = QPixmap(icon_path)
        if pixmap.isNull(): print(f"Advertencia: No se pudo cargar el icono en la ruta: {icon_path}")
        icon_label.setPixmap(pixmap.scaled(QSize(25, 25), Qt.KeepAspectRatio, Qt.SmoothTransformation))
        icon_layout.addWidget(icon_label)
        text_layout = QVBoxLayout(); text_layout.setSpacing(0)
        name_label = QLabel("Lobby Principal"); name_label.setStyleSheet(f"color: {COLOR_TEXT_PRIMARY}; font-size: 22px; font-weight: bold;")
        floor_label = QLabel("Piso 1"); floor_label.setStyleSheet(f"color: {COLOR_TEXT_SECONDARY}; font-size: 16px;")
        text_layout.addWidget(name_label); text_layout.addWidget(floor_label)
        layout.addWidget(icon_container); layout.addLayout(text_layout); layout.addStretch()
        return layout

    def _create_bottom_link(self):
        link_label = QLabel("\u2190 Volver al menú principal")
        link_label.setCursor(Qt.PointingHandCursor)
        link_label.setStyleSheet(f"color: {COLOR_TEXT_SECONDARY}; font-size: 16px;")
        return link_label


if __name__ == "__main__":
    app = QApplication(sys.argv)
    if not os.path.exists("../icons/llamada-telefonica.png"):
        print("Creando archivo de icono dummy 'llamada-telefonica.png'...")
        pixmap = QPixmap(32, 32)
        pixmap.fill(Qt.transparent)
        pixmap.save("llamada-telefonica.png")

    ventana = CallView()
    ventana.showFullScreen()
    sys.exit(app.exec_())