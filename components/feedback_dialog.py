from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QLineEdit,
    QTextEdit,
    QFrame,
)


class FeedbackDialog(QWidget):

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

FeedbackDialog{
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

QLineEdit,
QComboBox,
QTextEdit{

    background:#11151B;

    color:white;

    border:1px solid #313844;

    border-radius:10px;

    padding:10px;

    font-size:13px;

}

QComboBox::drop-down{
    border:none;
}

QPushButton{

    border:none;

    border-radius:10px;

    font-size:13px;

    font-weight:600;

    padding:10px;

}

QPushButton#gold{
    background:#E4B63A;
    color:black;
}

QPushButton#dark{
    background:#262C36;
    color:white;
}

QPushButton#gold:hover{
    background:#F2C95A;
}

QPushButton#dark:hover{
    background:#39414E;
}

""")

        root = QVBoxLayout(self)

        root.setAlignment(Qt.AlignCenter)

        self.card = QFrame()

        self.card.setObjectName("Card")

        self.card.setFixedSize(760, 620)

        root.addWidget(self.card)

        layout = QVBoxLayout(self.card)

        layout.setContentsMargins(
            35,
            30,
            35,
            30
        )

        layout.setSpacing(18)

        icon = QLabel("💬")

        icon.setAlignment(Qt.AlignCenter)

        icon.setStyleSheet("""
font-size:30px;
""")

        layout.addWidget(icon)

        title = QLabel("Send Feedback")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
font-size:24px;
font-weight:700;
""")

        layout.addWidget(title)

        layout.addWidget(QLabel("Type"))

        self.type_combo = QComboBox()

        self.type_combo.addItems([

            "Bug Report",

            "Feature Request",

            "Suggestion",

            "Question",

        ])

        layout.addWidget(self.type_combo)

        layout.addWidget(QLabel("Message"))

        self.description = QTextEdit()

        self.description.setPlaceholderText(
            "Describe your feedback..."
        )

        self.description.setMinimumHeight(220)

        layout.addWidget(self.description)

        buttons = QHBoxLayout()

        buttons.setSpacing(12)

        self.submit_btn = QPushButton(
            "Send Feedback"
        )

        self.submit_btn.setObjectName("gold")

        self.cancel_btn = QPushButton(
            "Cancel"
        )

        self.cancel_btn.setObjectName("dark")

        self.submit_btn.setFixedHeight(42)
        self.cancel_btn.setFixedHeight(42)

        buttons.addWidget(
            self.submit_btn,
            1
        )

        buttons.addWidget(
            self.cancel_btn,
            1
        )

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

        self.cancel_btn.clicked.connect(
            self.hide
        )

        self.submit_btn.clicked.connect(
            self.submit_feedback
        )
        
    # ==========================================
    # CLEAR
    # ==========================================

    def clear_form(self):

        self.type_combo.setCurrentIndex(0)

        self.description.clear()

        self.info_label.clear()


    # ==========================================
    # SHOW
    # ==========================================

    def show_dialog(self):

        if self.parent():

            self.setGeometry(
                self.parent().rect()
            )

        self.clear_form()

        self.raise_()

        self.show()


    # ==========================================
    # HIDE
    # ==========================================

    def hide_dialog(self):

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
    # VALIDATE
    # ==========================================

    def validate(self):

        message = (
            self.description
            .toPlainText()
            .strip()
        )

        if not message:

            self.show_message(

                "Please enter your feedback.",

                False

            )

            self.description.setFocus()

            return False

        if len(message) < 10:

            self.show_message(

                "Feedback is too short.",

                False

            )

            self.description.setFocus()

            return False

        return True


    # ==========================================
    # DATA
    # ==========================================

    def feedback_data(self):

        return {

            "category":
                self.type_combo.currentText(),

            "message":
                self.description
                .toPlainText()
                .strip(),

        }
        
    # ==========================================
    # SUBMIT
    # ==========================================

    def submit_feedback(self):

        if not self.validate():
            return

        from core.license import load_license
        from core.feedback_worker import FeedbackWorker

        license_data = load_license()

        payload = self.feedback_data()

        payload["license_key"] = (
            license_data.get("license_key", "")
            if license_data else ""
        )

        payload["app_version"] = "1.0.0"

        self.submit_btn.setEnabled(False)

        self.submit_btn.setText(
            "Sending..."
        )

        self.worker = FeedbackWorker(

            "https://nrkgakujpkcizhdoxkgn.supabase.co/functions/v1/feedback",

            payload

        )

        self.worker.success.connect(
            self.feedback_success
        )

        self.worker.failed.connect(
            self.feedback_failed
        )

        self.worker.start()


    # ==========================================
    # SUCCESS
    # ==========================================

    def feedback_success(self, message):

        self.submit_btn.setEnabled(True)

        self.submit_btn.setText(
            "Send Feedback"
        )

        self.show_message(

            "✓ Thank you for your feedback."

        )

        QTimer.singleShot(

            1200,

            self.hide_dialog

        )


    # ==========================================
    # FAILED
    # ==========================================

    def feedback_failed(self, message):

        self.submit_btn.setEnabled(True)

        self.submit_btn.setText(
            "Send Feedback"
        )

        self.show_message(

            message,

            False

        )

        self.description.setFocus()


    # ==========================================
    # EVENT
    # ==========================================

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:

            if not self.card.geometry().contains(
                event.pos()
            ):

                self.hide_dialog()

                return

        super().mousePressEvent(event)


    # ==========================================
    # RESIZE
    # ==========================================

    def resizeEvent(self, event):

        if self.parent():

            self.setGeometry(
                self.parent().rect()
            )

        super().resizeEvent(event)