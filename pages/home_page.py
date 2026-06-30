from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QLineEdit,
    QHBoxLayout,
)


class HomePage(QWidget):

    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
            QWidget{
                background:#111111;
                color:white;
            }

            QLabel{
                background:transparent;
            }

            QLineEdit{
                background:#1b1b1b;
                border:1px solid #333333;
                border-radius:10px;
                padding:14px;
                color:white;
                font-size:14px;
            }

            QLineEdit:focus{
                border:1px solid #d4af37;
            }

            QPushButton{
                background:#d4af37;
                color:black;
                border:none;
                border-radius:10px;
                font-size:15px;
                font-weight:bold;
                padding:15px;
            }

            QPushButton:hover{
                background:#e2bb54;
            }

            QPushButton:pressed{
                background:#c89b3c;
            }
        """)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(12)

        # =====================
        # LOGO
        # =====================

        self.logo = QLabel()

        pixmap = QPixmap("assets/logo.png")

        self.logo.setPixmap(
            pixmap.scaled(
                250,
                250,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        self.logo.setAlignment(Qt.AlignCenter)

        # =====================
        # TITLE
        # =====================

        self.title = QLabel("TubeFactory Pro")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setStyleSheet("""
            font-size:42px;
            font-weight:bold;
            color:#d4af37;
        """)

        # =====================

        self.subtitle = QLabel(
            "AI YouTube Content Studio"
        )

        self.subtitle.setAlignment(Qt.AlignCenter)

        self.subtitle.setStyleSheet("""
            font-size:18px;
            color:white;
        """)

        # =====================

        self.info = QLabel(
            "Masukkan License Key untuk mengaktifkan aplikasi."
        )

        self.info.setAlignment(Qt.AlignCenter)

        self.info.setStyleSheet("""
            color:#999999;
            font-size:13px;
        """)

        # =====================
        # LICENSE
        # =====================

        self.license_edit = QLineEdit()

        self.license_edit.setPlaceholderText(
            "Masukkan License Key..."
        )

        self.license_edit.setFixedWidth(520)
        self.license_edit.setFixedHeight(50)

        # =====================
        # BUTTON
        # =====================

        self.activate_btn = QPushButton(
            "AKTIVASI SEKARANG"
        )

        self.activate_btn.setFixedSize(520,60)

        self.check_btn = QPushButton(
            "CEK LISENSI"
        )

        self.check_btn.setFixedSize(520,50)

        self.check_btn.setStyleSheet("""
            QPushButton{
                background:#202020;
                color:white;
                border:1px solid #444444;
                border-radius:10px;
                font-size:14px;
                font-weight:bold;
            }

            QPushButton:hover{
                background:#2d2d2d;
            }
        """)

        # =====================
        # STATUS
        # =====================

        self.status = QLabel(
            "Status : Belum Diaktivasi"
        )

        self.status.setAlignment(Qt.AlignCenter)

        self.status.setStyleSheet("""
            color:#ffb347;
            font-size:13px;
        """)

        # =====================
        # FOOTER
        # =====================

        self.footer = QLabel(
            "TubeFactory\nby Lumintusuite.my.id"
        )

        self.footer.setAlignment(Qt.AlignCenter)

        self.footer.setStyleSheet("""
            color:#777777;
            font-size:12px;
        """)

        # =====================

        layout.addStretch()

        layout.addWidget(self.logo)

        layout.addWidget(self.title)

        layout.addWidget(self.subtitle)

        layout.addSpacing(12)

        layout.addWidget(self.info)

        layout.addSpacing(8)

        layout.addWidget(
            self.license_edit,
            alignment=Qt.AlignCenter
        )

        layout.addSpacing(10)

        layout.addWidget(
            self.activate_btn,
            alignment=Qt.AlignCenter
        )

        layout.addWidget(
            self.check_btn,
            alignment=Qt.AlignCenter
        )

        layout.addSpacing(8)

        layout.addWidget(self.status)

        layout.addSpacing(20)

        layout.addWidget(self.footer)

        layout.addStretch()

        self.setLayout(layout)