from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QProgressBar,
    QVBoxLayout,
)


class UpdateDialog(QDialog):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setWindowTitle(
            "Updating..."
        )

        self.setFixedSize(
            420,
            150
        )

        self.setModal(True)

        self.setWindowFlag(
            Qt.WindowContextHelpButtonHint,
            False
        )

        layout = QVBoxLayout(self)

        layout.setContentsMargins(
            24,
            24,
            24,
            24
        )

        layout.setSpacing(16)

        self.title = QLabel(
            "Downloading update..."
        )

        self.title.setStyleSheet("""

font-size:18px;

font-weight:bold;

""")

        layout.addWidget(
            self.title
        )

        self.progress = QProgressBar()

        self.progress.setRange(
            0,
            100
        )

        self.progress.setValue(
            0
        )

        layout.addWidget(
            self.progress
        )

        self.status = QLabel(
            "Preparing..."
        )

        layout.addWidget(
            self.status
        )

    # ==========================================
    # PROGRESS
    # ==========================================

    def set_progress(
        self,
        value
    ):

        self.progress.setValue(
            value
        )

        self.status.setText(
            f"{value}%"
        )

    # ==========================================
    # STATUS
    # ==========================================

    def set_status(
        self,
        text
    ):

        self.status.setText(
            text
        )