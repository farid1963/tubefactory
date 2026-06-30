from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QSizePolicy
)
from PySide6.QtGui import QPixmap


class Sidebar(QWidget):

    menu_clicked = Signal(str)

    def __init__(self):
        super().__init__()

        self.setObjectName("Sidebar")
        self.setFixedWidth(250)
        
        self.buttons = {}

        self.current_page = "dashboard"

        self.setStyleSheet("""

        #Sidebar{

            background:#101317;

            border:none;

        }

        QLabel{

            background:transparent;

            color:white;

        }

        QPushButton{

            background:transparent;

            border:none;

            border-radius:16px;

            text-align:left;

            padding-left:18px;

            font-size:14px;

            font-weight:600;

            color:#C4CAD4;

        }

        QPushButton:hover{

            background:#1D2128;

            color:white;

        }

        QPushButton:pressed{

            background:#2A2110;

            color:#F0BC3A;

        }

        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20,20,20,20)
        layout.setSpacing(8)

        logo = QLabel()

        pix = QPixmap("assets/logo.png")

        if not pix.isNull():

            logo.setPixmap(
                pix.scaled(
                    92,
                    92,
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
            )

        logo.setAlignment(Qt.AlignCenter)

        layout.addWidget(logo)

        title = QLabel("TubeFactory Pro")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
        font-size:18px;
        font-weight:bold;
        color:#d4af37;
        """)

        layout.addWidget(title)
        
        subtitle = QLabel("Creator Toolkit")

        subtitle.setAlignment(Qt.AlignCenter)

        subtitle.setStyleSheet("""

        color:#7D8693;

        font-size:12px;

        """)

        layout.addWidget(subtitle)

        layout.addSpacing(32)

        self.dashboard_btn = self.create_button(
            "🏠 Dashboard",
            "dashboard"
        )

        self.manual_btn = self.create_button(
            "🎬 Create Video",
            "manual"
        )

        self.auto_btn = self.create_button(
            "📁 Excel Generator",
            "auto"
        )

        self.video_looper_btn = self.create_button(
            "🔁 Video Looper",
            "looper"
        )

        self.ai_studio_btn = self.create_button(
            "🤖 AI Studio",
            "ai"
        )

        self.settings_btn = self.create_button(
            "⚙ Settings",
            "settings"
        )

        self.log_btn = self.create_button(
            "📜 Logs",
            "logs"
        )
        
        self.update_active_menu()

        layout.addStretch()

        footer = QLabel(

        "TubeFactory Pro\nv1.0.0"

        )
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("""

        color:#6F7783;

        font-size:11px;

        line-height:18px;

        """)

        layout.addWidget(footer)

    def create_button(self, text, page):

        btn = QPushButton(text)

        btn.setFixedHeight(46)

        btn.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed
        )

        btn.clicked.connect(
            lambda: self.change_page(page)
        )

        self.layout().addWidget(btn)

        self.buttons[page] = btn

        return btn
        
    def change_page(self, page):

        self.current_page = page

        self.update_active_menu()

        self.menu_clicked.emit(page)
        
    def update_active_menu(self):

        for name, btn in self.buttons.items():

            if name == self.current_page:

                btn.setStyleSheet("""

    background:#2A2110;

    color:#F0BC3A;

    border:none;

    border-radius:16px;

    padding-left:18px;

    text-align:left;

    font-size:14px;

    font-weight:700;

    """)

            else:

                btn.setStyleSheet("""

    background:transparent;

    color:#C4CAD4;

    border:none;

    border-radius:16px;

    padding-left:18px;

    text-align:left;

    font-size:14px;

    font-weight:600;

    """)