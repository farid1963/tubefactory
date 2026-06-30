from PySide6.QtCore import Qt, Signal, QTimer
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
)

from core.dashboard_service import DashboardService


class LicenseManager(QWidget):

    released = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setGeometry(parent.rect())
        self.hide()

        self.build_ui()

    # ==========================================
    # UI
    # ==========================================

    def build_ui(self):

        self.setAttribute(
            Qt.WA_StyledBackground,
            True
        )

        self.setStyleSheet("""

LicenseManager{
    background:rgba(0,0,0,180);
}

QFrame#Card{
    background:#181C24;
    border:1px solid #313844;
    border-radius:18px;
}

QLabel{
    color:white;
    background:transparent;
}

QPushButton{
    border:none;
    border-radius:10px;
    padding:10px;
    font-size:13px;
    font-weight:600;
}

QPushButton#gold{
    background:#E4B63A;
    color:black;
}

QPushButton#dark{
    background:#262C36;
    color:white;
}

QPushButton:hover{
    background:#39414E;
}

QPushButton#gold:hover{
    background:#F0C44A;
}

""")

        root = QVBoxLayout(self)
        root.setAlignment(Qt.AlignCenter)

        self.card = QFrame()
        self.card.setObjectName("Card")
        self.card.setFixedSize(760, 500)

        root.addWidget(self.card)

        layout = QVBoxLayout(self.card)

        layout.setContentsMargins(
            35,
            30,
            35,
            30
        )

        layout.setSpacing(18)

        icon = QLabel("🔑")
        icon.setAlignment(Qt.AlignCenter)
        icon.setStyleSheet("""
font-size:30px;
""")

        layout.addWidget(icon)

        title = QLabel("License Manager")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
font-size:24px;
font-weight:700;
""")

        layout.addWidget(title)

        grid = QGridLayout()

        grid.setHorizontalSpacing(30)
        grid.setVerticalSpacing(16)

        self.key_value = QLabel("-")
        self.user_value = QLabel("-")
        self.status_value = QLabel("-")
        self.device_value = QLabel("-")
        self.type_value = QLabel("-")
        self.expired_value = QLabel("-")

        rows = [

            ("License Key", self.key_value),

            ("User", self.user_value),

            ("Status", self.status_value),

            ("Device", self.device_value),

            ("Type", self.type_value),

            ("Expired", self.expired_value),

        ]

        for row, (text, value) in enumerate(rows):

            label = QLabel(text)

            label.setFixedWidth(120)

            label.setStyleSheet("""
color:#9FA7B3;
font-size:13px;
""")

            value.setWordWrap(True)

            value.setStyleSheet("""
font-size:15px;
font-weight:600;
color:white;
""")

            grid.addWidget(label, row, 0)
            grid.addWidget(value, row, 1)

        layout.addLayout(grid)

        buttons = QHBoxLayout()

        buttons.setSpacing(10)

        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setObjectName("gold")

        self.release_btn = QPushButton("Release Device")
        self.release_btn.setObjectName("dark")

        self.copy_btn = QPushButton("Copy Key")
        self.copy_btn.setObjectName("dark")

        self.close_btn = QPushButton("Close")
        self.close_btn.setObjectName("dark")

        for btn in (

            self.refresh_btn,

            self.release_btn,

            self.copy_btn,

            self.close_btn,

        ):

            btn.setFixedHeight(42)

            buttons.addWidget(btn)

        layout.addLayout(buttons)

        self.info_label = QLabel("")

        self.info_label.setAlignment(
            Qt.AlignCenter
        )

        self.info_label.setStyleSheet("""
font-size:12px;
color:#57D66A;
""")

        layout.addStretch()

        layout.addWidget(self.info_label)

        self.close_btn.clicked.connect(
            self.hide_manager
        )

        self.copy_btn.clicked.connect(
            self.copy_license
        )

        self.refresh_btn.clicked.connect(
            self.refresh_license
        )

        self.release_btn.clicked.connect(
            self.released.emit
        )
        
    # ==========================================
    # DATA
    # ==========================================

    def set_data(self, data):

        self.key_value.setText(
            str(data.get("license_key", "-"))
        )

        self.user_value.setText(
            str(data.get("user", "-"))
        )

        self.status_value.setText(
            str(data.get("status", "-"))
        )

        self.device_value.setText(
            str(
                data.get(
                    "device_name",
                    data.get("device", "-")
                )
            )
        )

        self.type_value.setText(
            str(data.get("type", "-"))
        )

        self.expired_value.setText(
            str(data.get("expired", "-"))
        )

    # ==========================================
    # COPY
    # ==========================================

    def copy_license(self):

        key = self.key_value.text().strip()

        if key in ("", "-"):

            self.show_message(
                "No license key available.",
                False
            )

            return

        QGuiApplication.clipboard().setText(key)

        self.show_message(
            "✓ License key copied."
        )

    # ==========================================
    # REFRESH
    # ==========================================

    def refresh_license(self):

        key = self.key_value.text().strip()

        if key in ("", "-"):

            # fallback dari parent Dashboard
            if self.parent() and hasattr(self.parent(), "license_key"):
                key = self.parent().license_key

        if key in ("", "-"):

            self.show_message(
                "License key not found.",
                False
            )

            return

        self.refresh_btn.setEnabled(False)
        self.refresh_btn.setText("Refreshing...")

        try:

            service = DashboardService(key)

            result = service.fetch()

            if result.get("success"):

                payload = result.get("member", result)

                self.set_data({

                    "license_key": payload.get(
                        "license_key",
                        key
                    ),

                    "user": payload.get(
                        "username",
                        payload.get(
                            "user",
                            "-"
                        )
                    ),

                    "status": payload.get(
                        "status",
                        "-"
                    ),

                    "device_name": payload.get(
                        "device_name",
                        payload.get(
                            "device",
                            "Windows PC"
                        )
                    ),

                    "type": payload.get(
                        "license_type",
                        payload.get(
                            "type",
                            "-"
                        )
                    ),

                    "expired": payload.get(
                        "expired",
                        payload.get(
                            "expired_at",
                            "-"
                        )
                    )

                })

                self.show_message(
                    "✓ License refreshed."
                )

            else:

                self.show_message(

                    result.get(
                        "message",
                        "Refresh failed."
                    ),

                    False

                )

        except Exception as e:

            self.show_message(
                str(e),
                False
            )

        finally:

            self.refresh_btn.setEnabled(True)
            self.refresh_btn.setText("Refresh")
            
    # ==========================================
    # SHOW
    # ==========================================

    def show_manager(self):

        if self.parent():
            self.setGeometry(self.parent().rect())

        self.reset_release_button()

        self.info_label.clear()

        self.raise_()

        self.show()
        
    def resizeEvent(self, event):

        if self.parent():
            self.setGeometry(self.parent().rect())

        super().resizeEvent(event)


    # ==========================================
    # HIDE
    # ==========================================

    def hide_manager(self):

        self.reset_release_button()

        self.info_label.clear()

        self.hide()


    # ==========================================
    # MESSAGE
    # ==========================================

    def show_message(
        self,
        text,
        success=True
    ):

        color = "#57D66A"

        if not success:
            color = "#FF6666"

        self.info_label.setStyleSheet(f"""
color:{color};
font-size:12px;
font-weight:600;
padding-top:6px;
""")

        self.info_label.setText(text)

        QTimer.singleShot(
            2500,
            self.info_label.clear
        )


    # ==========================================
    # CLEAR
    # ==========================================

    def clear(self):

        self.key_value.setText("-")
        self.user_value.setText("-")
        self.status_value.setText("-")
        self.device_value.setText("-")
        self.type_value.setText("-")
        self.expired_value.setText("-")

        self.info_label.clear()


    # ==========================================
    # EVENT
    # ==========================================

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:

            if not self.card.geometry().contains(
                event.pos()
            ):

                self.hide_manager()

                return

        super().mousePressEvent(event)


    # ==========================================
    # RELEASE
    # ==========================================

    def request_release(self):

        self.show_message(
            "Click Release again to confirm.",
            False
        )

        self.release_btn.setText(
            "Confirm Release"
        )

        try:
            self.release_btn.clicked.disconnect()
        except Exception:
            pass

        self.release_btn.clicked.connect(
            self.confirm_release
        )


    def confirm_release(self):

        self.release_btn.setEnabled(False)

        self.release_btn.setText(
            "Releasing..."
        )

        self.released.emit()


    # ==========================================
    # RESET RELEASE BUTTON
    # ==========================================

    def reset_release_button(self):

        try:
            self.release_btn.clicked.disconnect()
        except Exception:
            pass

        self.release_btn.clicked.connect(
            self.request_release
        )

        self.release_btn.setEnabled(True)

        self.release_btn.setText(
            "Release Device"
        )