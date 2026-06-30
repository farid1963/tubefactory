from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class AutoWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("TubeFactory Pro - Video Factory")
        self.resize(1200, 700)

        layout = QVBoxLayout()

        title = QLabel("AUTO MODE")
        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:#d4af37;
        """)

        layout.addWidget(title)

        self.setLayout(layout)