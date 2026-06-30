from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTextEdit,
    QFrame,
    QProgressBar
)

from components.sidebar import Sidebar


class LogPage(QWidget):

    def __init__(self):
        super().__init__()

        root = QHBoxLayout()

        # ======================
        # SIDEBAR
        # ======================

        self.sidebar = Sidebar()
        root.addWidget(self.sidebar)

        # ======================
        # CONTENT
        # ======================

        content = QVBoxLayout()

        title = QLabel("LOG GENERATOR")

        title.setStyleSheet("""
            font-size:34px;
            font-weight:bold;
            color:#d4af37;
        """)

        subtitle = QLabel(
            "Monitoring proses generate album"
        )

        subtitle.setStyleSheet("""
            color:#aaaaaa;
            font-size:14px;
        """)

        # ======================
        # LOG CARD
        # ======================

        log_card = QFrame()

        log_card.setStyleSheet("""
        QFrame{
            background:#151515;
            border:1px solid #d4af37;
            border-radius:12px;
        }
        """)

        log_layout = QVBoxLayout()

        log_title = QLabel(
            "ACTIVITY LOG"
        )

        log_title.setStyleSheet("""
            color:#d4af37;
            font-size:18px;
            font-weight:bold;
        """)

        self.log_text = QTextEdit()

        self.log_text.setReadOnly(True)

        self.log_text.setStyleSheet("""
        QTextEdit{
            background:#101010;
            border:1px solid #333;
            color:#00ff88;
            font-family:Consolas;
            font-size:12px;
        }
        """)

        self.log_text.append(
            "[READY] Pabrik Lagu PRO siap digunakan"
        )

        log_layout.addWidget(log_title)
        log_layout.addWidget(self.log_text)

        log_card.setLayout(log_layout)

        content.addWidget(log_card)

        # ======================
        # PROGRESS CARD
        # ======================

        progress_card = QFrame()

        progress_card.setStyleSheet("""
        QFrame{
            background:#151515;
            border:1px solid #444;
            border-radius:12px;
        }
        """)

        progress_layout = QVBoxLayout()

        progress_title = QLabel(
            "PROGRESS"
        )

        progress_title.setStyleSheet("""
            color:#d4af37;
            font-weight:bold;
        """)

        self.progress = QProgressBar()

        self.progress.setValue(0)

        self.progress.setStyleSheet("""
        QProgressBar{
            border:1px solid #444;
            background:#101010;
            height:25px;
            text-align:center;
        }

        QProgressBar::chunk{
            background:#d4af37;
        }
        """)

        progress_layout.addWidget(progress_title)
        progress_layout.addWidget(self.progress)

        progress_card.setLayout(progress_layout)

        content.addWidget(progress_card)

        # ======================
        # STATS CARD
        # ======================

        stats_card = QFrame()

        stats_card.setStyleSheet("""
        QFrame{
            background:#151515;
            border:1px solid #444;
            border-radius:12px;
        }
        """)

        stats_layout = QHBoxLayout()

        self.total_album = QLabel(
            "Total Album : 0"
        )

        self.finished_album = QLabel(
            "Selesai : 0"
        )

        self.remaining_album = QLabel(
            "Sisa : 0"
        )

        for lbl in [
            self.total_album,
            self.finished_album,
            self.remaining_album
        ]:

            lbl.setStyleSheet("""
                font-size:14px;
                color:white;
            """)

            stats_layout.addWidget(lbl)

        stats_card.setLayout(stats_layout)

        content.addWidget(stats_card)
        
        self.stop_btn = QPushButton(
            "🛑 STOP GENERATION"
        )
        
        self.stop_btn.hide()

        self.stop_btn.setMinimumWidth(220)

        self.stop_btn.setMinimumHeight(55)

        self.stop_btn.setStyleSheet("""
        QPushButton{
            background:#d32f2f;
            color:white;
            font-size:16px;
            font-weight:bold;
            border:none;
            border-radius:10px;
            padding:10px;
        }
        QPushButton:hover{
            background:#ef5350;
        }
        """)

        stop_row = QHBoxLayout()

        stop_row.addStretch()

        stop_row.addWidget(
            self.stop_btn
        )

        stop_row.addStretch()

        content.addLayout(
            stop_row
        )

        content.addStretch()

        wrapper = QWidget()
        wrapper.setLayout(content)

        root.addWidget(wrapper)

        self.setLayout(root)

    # ======================
    # FUNCTIONS
    # ======================

    def add_log(self, text):
        self.log_text.append(text)

    def update_progress(
        self,
        percent,
        total,
        finished
    ):

        self.progress.setValue(percent)

        self.total_album.setText(
            f"Total Album : {total}"
        )

        self.finished_album.setText(
            f"Selesai : {finished}"
        )

        self.remaining_album.setText(
            f"Sisa : {total-finished}"
        )