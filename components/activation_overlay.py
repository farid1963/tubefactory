from PySide6.QtCore import (
    Qt,
    QEasingCurve,
    QRect,
    QPropertyAnimation,
    QParallelAnimationGroup,
)

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QLineEdit,
    QGraphicsOpacityEffect,
)


class ActivationOverlay(QWidget):

    def __init__(self, parent):

        super().__init__(parent)

        self.setGeometry(parent.rect())

        self.hide()

        self.build_ui()

    # ==================================================
    # UI
    # ==================================================

    def build_ui(self):

        self.setStyleSheet("""

QFrame#Card{
    background:#171B22;
    border:1px solid #313844;
    border-radius:20px;
}

QLabel{
    background:transparent;
    border:none;
    color:white;
}

QLineEdit{
    background:#101317;
    border:1px solid #313844;
    border-radius:10px;
    color:white;
    padding:12px;
    font-size:14px;
}

QPushButton{
    border:none;
    border-radius:10px;
    padding:12px;
    font-weight:bold;
    font-size:14px;
}

QPushButton#primary{
    background:#E4B63A;
    color:black;
}

QPushButton#primary:hover{
    background:#F2C94C;
}

QPushButton#secondary{
    background:#262C36;
    color:white;
}

QPushButton#secondary:hover{
    background:#313844;
}

""")

        # ==========================================
        # BACKGROUND
        # ==========================================

        self.setAttribute(
            Qt.WA_StyledBackground,
            True
        )

        self.setStyleSheet(
            self.styleSheet() +
            """
ActivationOverlay{
    background:rgba(0,0,0,170);
}
"""
        )

        root = QVBoxLayout(self)

        root.setContentsMargins(
            0,
            0,
            0,
            0
        )

        root.setAlignment(
            Qt.AlignCenter
        )

        # ==========================================
        # CARD
        # ==========================================

        self.card = QFrame()

        self.card.setObjectName(
            "Card"
        )

        self.card.setFixedSize(
            520,
            340
        )

        root.addWidget(
            self.card,
            alignment=Qt.AlignCenter
        )

        layout = QVBoxLayout(
            self.card
        )

        layout.setContentsMargins(
            36,
            30,
            36,
            30
        )

        layout.setSpacing(16)

        # ==========================================
        # ICON
        # ==========================================

        icon = QLabel("🔑")

        icon.setAlignment(
            Qt.AlignCenter
        )

        icon.setStyleSheet("""
font-size:54px;
border:none;
""")

        layout.addWidget(icon)

        # ==========================================
        # TITLE
        # ==========================================

        title = QLabel(
            "Activate License"
        )

        title.setAlignment(
            Qt.AlignCenter
        )

        title.setStyleSheet("""
font-size:28px;
font-weight:bold;
border:none;
""")

        layout.addWidget(title)

        # ==========================================
        # SUBTITLE
        # ==========================================

        subtitle = QLabel(
            "Unlock all premium features using your\nTubeFactory Pro License Key."
        )

        subtitle.setAlignment(
            Qt.AlignCenter
        )

        subtitle.setStyleSheet("""
font-size:13px;
color:#B7BDC7;
border:none;
""")

        layout.addWidget(subtitle)

        # ==========================================
        # INPUT
        # ==========================================

        self.license_edit = QLineEdit()

        self.license_edit.setPlaceholderText(
            "XXXX-XXXX-XXXX-XXXX"
        )

        self.license_edit.setFixedHeight(
            46
        )

        layout.addWidget(
            self.license_edit
        )

        # ==========================================
        # STATUS
        # ==========================================

        self.status = QLabel(
            "Ready"
        )

        self.status.setAlignment(
            Qt.AlignCenter
        )

        self.status.setStyleSheet("""
font-size:12px;
color:#9AA4B2;
border:none;
""")

        layout.addWidget(
            self.status
        )

        # ==========================================
        # BUTTONS
        # ==========================================

        buttons = QHBoxLayout()

        buttons.setSpacing(12)

        self.activate_btn = QPushButton(
            "Activate License"
        )

        self.activate_btn.setObjectName(
            "primary"
        )

        buttons.addWidget(
            self.activate_btn
        )

        self.close_btn = QPushButton(
            "Cancel"
        )

        self.close_btn.setObjectName(
            "secondary"
        )

        buttons.addWidget(
            self.close_btn
        )

        layout.addLayout(
            buttons
        )
        
    # ==================================================
    # SHOW
    # ==================================================

    def show_overlay(self):

        self.raise_()

        self.show()

        self.setGeometry(
            self.parent().rect()
        )

        # Opacity Effect
        self.opacity = QGraphicsOpacityEffect(self)

        self.setGraphicsEffect(
            self.opacity
        )

        self.opacity.setOpacity(0)

        fade = QPropertyAnimation(
            self.opacity,
            b"opacity"
        )

        fade.setDuration(180)

        fade.setStartValue(0)

        fade.setEndValue(1)

        fade.setEasingCurve(
            QEasingCurve.OutCubic
        )

        # Card Zoom

        end_rect = self.card.geometry()

        start_rect = QRect(
            end_rect.center().x() - int(end_rect.width() * 0.45),
            end_rect.center().y() - int(end_rect.height() * 0.45),
            int(end_rect.width() * 0.9),
            int(end_rect.height() * 0.9)
        )

        zoom = QPropertyAnimation(
            self.card,
            b"geometry"
        )

        zoom.setDuration(180)

        zoom.setStartValue(
            start_rect
        )

        zoom.setEndValue(
            end_rect
        )

        zoom.setEasingCurve(
            QEasingCurve.OutBack
        )

        self.anim = QParallelAnimationGroup()

        self.anim.addAnimation(
            fade
        )

        self.anim.addAnimation(
            zoom
        )

        self.anim.start()

        self.license_edit.setFocus()

    # ==================================================
    # HIDE
    # ==================================================

    def hide_overlay(self):

        self.hide()

    # ==================================================
    # STATUS
    # ==================================================

    def set_status(
        self,
        text,
        success=False
    ):

        self.status.setText(
            text
        )

        if success:

            self.status.setStyleSheet("""
font-size:12px;
color:#55D66A;
border:none;
""")

        else:

            self.status.setStyleSheet("""
font-size:12px;
color:#FF7070;
border:none;
""")

    # ==================================================
    # ACTIVATING
    # ==================================================

    def activating(self):

        self.activate_btn.setEnabled(
            False
        )

        self.activate_btn.setText(
            "Activating..."
        )

        self.status.setText(
            "Connecting to license server..."
        )

        self.status.setStyleSheet("""
font-size:12px;
color:#9AA4B2;
border:none;
""")

    # ==================================================
    # RESET
    # ==================================================

    def reset(self):

        self.activate_btn.setEnabled(
            True
        )

        self.activate_btn.setText(
            "Activate License"
        )

        self.license_edit.clear()

        self.status.setText(
            "Ready"
        )

        self.status.setStyleSheet("""
font-size:12px;
color:#9AA4B2;
border:none;
""")