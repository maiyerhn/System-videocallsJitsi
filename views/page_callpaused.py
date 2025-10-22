import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QHBoxLayout,
    QSpacerItem, QSizePolicy
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QPixmap, QFont

# --- Constantes de Estilo ---
COLOR_BACKGROUND = "#192A56"
COLOR_CARD_BACKGROUND = "#273C75"
COLOR_TEXT_PRIMARY = "#FFFFFF"
COLOR_TEXT_SECONDARY = "#B2BEC3"
COLOR_ACCENT = "#44BD32"
COLOR_BUTTON_RED = "#D63031"
COLOR_KIOSK_BG = "#4A65A0"
COLOR_WARNING_ORANGE = "#F0932B"

# --- Ruta base robusta ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class OnHoldView(QWidget):
    """
    Widget que representa la pantalla cuando una llamada ha sido puesta en espera.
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
        on_hold_panel = self._create_on_hold_widget()
        card_layout.addWidget(on_hold_panel, 1)

        end_call_button = QPushButton("Finalizar llamada")
        end_call_button.setFixedHeight(55)
        end_call_button.setCursor(Qt.PointingHandCursor)
        end_call_button.setStyleSheet(f"""
            background-color: {COLOR_BUTTON_RED}; color: {COLOR_TEXT_PRIMARY};
            font-size: 18px; font-weight: bold; border-radius: 8px; border: none;
        """)
        card_layout.addWidget(end_call_button)
        
        return card

    def _create_on_hold_widget(self):
        """
        Crea el panel central que informa al usuario que la llamada está en espera.
        El centrado horizontal ahora se gestiona con layouts dedicados para mayor robustez.
        """
        container = QWidget()
        container.setStyleSheet(f"""
            border: 1px solid {COLOR_TEXT_SECONDARY};
            border-radius: 8px;
        """)

        # Layout principal vertical para el contenido del panel de espera
        layout = QVBoxLayout(container)
        # NOTA: Mantenemos tu línea original como pediste. Aunque ahora es redundante,
        # no se ha eliminado. El nuevo método es más explícito.
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(15)

        # --- Creación de Widgets (sin cambios) ---
        icon = QLabel("00")
        icon.setFixedSize(60, 60)
        icon.setAlignment(Qt.AlignCenter)
        icon.setStyleSheet(f"""
            background-color: {COLOR_WARNING_ORANGE}; color: {COLOR_TEXT_PRIMARY};
            border-radius: 30px; font-size: 20px; font-weight: bold; border: none;
        """)

        title = QLabel("Llamada en espera")
        title.setStyleSheet(f"color: {COLOR_TEXT_PRIMARY}; font-size: 24px; font-weight: bold; border: none;")

        description = QLabel(
            "El operador ha puesto la llamada en espera temporalmente.\n"
            "Por favor manténgase en línea, será atendido en breve."
        )
        description.setWordWrap(True)
        description.setAlignment(Qt.AlignCenter)
        description.setStyleSheet(f"color: {COLOR_TEXT_SECONDARY}; font-size: 16px; border: none;")
        description.setMaximumWidth(450)

        # --- Lógica de Layout Mejorada ---

        # Espaciador para empujar todo el contenido hacia el centro verticalmente
        layout.addStretch(1)

        # NUEVO: Layout horizontal para centrar el icono explícitamente
        icon_layout = QHBoxLayout()
        icon_layout.addStretch(1)  # Espacio flexible a la izquierda
        icon_layout.addWidget(icon)
        icon_layout.addStretch(1)  # Espacio flexible a la derecha
        layout.addLayout(icon_layout) # Añadimos el layout horizontal al layout vertical principal

        # NUEVO: Layout horizontal para centrar el título
        title_layout = QHBoxLayout()
        title_layout.addStretch(1)
        title_layout.addWidget(title)
        title_layout.addStretch(1)
        layout.addLayout(title_layout)

        # NUEVO: Layout horizontal para centrar la descripción
        description_layout = QHBoxLayout()
        description_layout.addStretch(1)
        description_layout.addWidget(description)
        description_layout.addStretch(1)
        layout.addLayout(description_layout)

        # Espaciador para finalizar el centrado vertical
        layout.addStretch(1)

        return container

    # --- Métodos Reutilizados de Vistas Anteriores (sin cambios) ---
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
    if not os.path.exists("llamada-telefonica.png"):
        pixmap = QPixmap(32, 32)
        pixmap.fill(Qt.transparent)
        pixmap.save("llamada-telefonica.png")

    ventana = OnHoldView()
    ventana.showFullScreen()
    sys.exit(app.exec_())