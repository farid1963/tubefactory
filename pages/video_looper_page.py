import os

from PySide6.QtWidgets import (

    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QFileDialog,
    QSpinBox,
    QCheckBox,
    QMessageBox
)

from PySide6.QtCore import Qt

from pages.video_looper_worker import (
    VideoLooperWorker
)

from components.sidebar import Sidebar


class VideoLooperPage(QWidget):

    def __init__(self):

        super().__init__()

        root = QHBoxLayout()

        self.sidebar = Sidebar()

        root.addWidget(
            self.sidebar
        )

        self.content_widget = QWidget()

        self.setup_ui()

        root.addWidget(
            self.content_widget
        )

        self.setLayout(
            root
        )

    def setup_ui(self):

        layout = QVBoxLayout()
        
        title = QLabel(
            "VIDEO LOOPER PRO"
        )

        title.setStyleSheet("""
            font-size:34px;
            font-weight:bold;
            color:#d4af37;
        """)

        subtitle = QLabel(
            "Create Endless Ambience Videos Automatically"
        )

        subtitle.setStyleSheet("""
            color:#aaaaaa;
            font-size:14px;
        """)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        
        stats_row = QHBoxLayout()

        card_style = """
        QLabel{
            background:#151515;
            border:1px solid #2d2d2d;
            border-radius:10px;
            padding:20px;
            color:#d4af37;
            font-size:14px;
            font-weight:bold;
        }
        """

        self.video_count_label = QLabel(
            "VIDEO FILES\n0"
        )

        self.music_count_label = QLabel(
            "MUSIC FILES\n0"
        )

        self.duration_label = QLabel(
            "DURATION\n-"
        )

        self.status_label = QLabel(
            "🟡\nWAITING"
        )

        for card in [

            self.video_count_label,

            self.music_count_label,

            self.duration_label,

            self.status_label

        ]:

            card.setStyleSheet(
                card_style
            )

            card.setMinimumHeight(
                90
            )

            card.setAlignment(
                Qt.AlignCenter
            )

            stats_row.addWidget(
                card
            )

        layout.addLayout(
            stats_row
        )
        
        from PySide6.QtWidgets import QFrame
        
        feature_card = QFrame()

        feature_card.setStyleSheet("""
        QFrame{
            background:#151515;
            border:1px solid #d4af37;
            border-radius:12px;
        }
        """)

        feature_layout = QVBoxLayout()

        feature_title = QLabel(
            "🔁 VIDEO LOOPER PRO"
        )

        feature_title.setStyleSheet("""
            color:#d4af37;
            font-size:18px;
            font-weight:bold;
        """)

        feature_layout.addWidget(
            feature_title
        )

        feature_layout.addWidget(
            QLabel(
                "Create 1H • 3H • 8H • 12H ambience videos automatically"
            )
        )

        feature_layout.addWidget(
            QLabel(
                "✓ Smooth Loop    ✓ Audio Merger    ✓ Fade In/Out    ✓ Auto Duration Engine"
            )
        )

        ready_label = QLabel(
            "🟢 SYSTEM READY"
        )

        ready_label.setStyleSheet("""
            color:#00cc66;
            font-size:14px;
            font-weight:bold;
        """)

        feature_layout.addWidget(
            ready_label
        )

        feature_card.setLayout(
            feature_layout
        )

        layout.addWidget(
            feature_card
        )

        # ==========================
        # VIDEO FOLDER
        # ==========================

        layout.addWidget(
            QLabel(
                "Input Video Folder"
            )
        )

        video_layout = QHBoxLayout()

        self.video_folder_edit = QLineEdit()

        self.video_folder_btn = QPushButton(
            "Browse"
        )

        self.video_folder_btn.clicked.connect(
            self.browse_video_folder
        )

        video_layout.addWidget(
            self.video_folder_edit
        )

        video_layout.addWidget(
            self.video_folder_btn
        )

        layout.addLayout(
            video_layout
        )

        # ==========================
        # MUSIC FOLDER
        # ==========================

        layout.addWidget(
            QLabel(
                "Input Music Folder"
            )
        )

        music_layout = QHBoxLayout()

        self.music_folder_edit = QLineEdit()

        self.music_folder_btn = QPushButton(
            "Browse"
        )

        self.music_folder_btn.clicked.connect(
            self.browse_music_folder
        )

        music_layout.addWidget(
            self.music_folder_edit
        )

        music_layout.addWidget(
            self.music_folder_btn
        )

        layout.addLayout(
            music_layout
        )
        
        layout.addWidget(
            QLabel("Video Preview")
        )

        self.video_preview = QLabel(
            "No video selected"
        )

        self.video_preview.setMinimumHeight(
            100
        )

        self.video_preview.setStyleSheet("""
            background:#151515;
            border:1px solid #2d2d2d;
            padding:10px;
            border-radius:10px;
        """)

        layout.addWidget(
            self.video_preview
        )

        # ==========================
        # OUTPUT FOLDER
        # ==========================

        layout.addWidget(
            QLabel(
                "Output Folder"
            )
        )

        output_layout = QHBoxLayout()

        self.output_folder_edit = QLineEdit()

        self.output_folder_btn = QPushButton(
            "Browse"
        )

        self.output_folder_btn.clicked.connect(
            self.browse_output_folder
        )

        output_layout.addWidget(
            self.output_folder_edit
        )

        output_layout.addWidget(
            self.output_folder_btn
        )

        layout.addLayout(
            output_layout
        )
        
        layout.addWidget(
            QLabel("Music Preview")
        )

        self.music_preview = QLabel(
            "No music selected"
        )

        self.music_preview.setMinimumHeight(
            100
        )

        self.music_preview.setStyleSheet("""
            background:#151515;
            border:1px solid #2d2d2d;
            padding:10px;
            border-radius:10px;
        """)

        layout.addWidget(
            self.music_preview
        )

        # ==========================
        # DURATION
        # ==========================

        layout.addWidget(
            QLabel(
                "Target Duration"
            )
        )

        duration_layout = QHBoxLayout()

        self.hour_spin = QSpinBox()
        self.hour_spin.setRange(0, 999)
        self.hour_spin.setValue(0)

        self.minute_spin = QSpinBox()
        self.minute_spin.setRange(0, 59)
        
        self.hour_spin.valueChanged.connect(
            self.update_duration_preview
        )

        self.minute_spin.valueChanged.connect(
            self.update_duration_preview
        )

        duration_layout.addWidget(
            QLabel("Hour")
        )

        duration_layout.addWidget(
            self.hour_spin
        )

        duration_layout.addWidget(
            QLabel("Minute")
        )

        duration_layout.addWidget(
            self.minute_spin
        )

        layout.addLayout(
            duration_layout
        )

        # ==========================
        # OPTIONS
        # ==========================

        self.smooth_loop_checkbox = (
            QCheckBox(
                "Smooth Loop"
            )
        )

        self.smooth_loop_checkbox.setChecked(
            True
        )

        self.mute_audio_checkbox = (
            QCheckBox(
                "Mute Original Video Audio"
            )
        )

        self.mute_audio_checkbox.setChecked(
            True
        )

        layout.addWidget(
            self.smooth_loop_checkbox
        )

        layout.addWidget(
            self.mute_audio_checkbox
        )

        # ==========================
        # OUTPUT NAME
        # ==========================

        layout.addWidget(
            QLabel(
                "Output Name"
            )
        )

        self.output_name_edit = QLineEdit()

        self.output_name_edit.setPlaceholderText(
            "Optional"
        )

        layout.addWidget(
            self.output_name_edit
        )

        # ==========================
        # GENERATE
        # ==========================

        self.generate_btn = QPushButton(
            "🎬 GENERATE VIDEO LOOP"
        )
        
        self.generate_btn.setMinimumHeight(
            50
        )

        self.generate_btn.setStyleSheet("""
        QPushButton{
            background:#d4af37;
            color:black;
            font-size:16px;
            font-weight:bold;
            border-radius:10px;
        }
        QPushButton:hover{
            background:#e5c158;
        }
        """)

        self.generate_btn.clicked.connect(
            self.start_generate
        )

        layout.addWidget(
            self.generate_btn
        )

        layout.addStretch()

        self.content_widget.setLayout(
            layout
        )

    def browse_video_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Video Folder"
        )

        if folder:
            
            videos = [

                f for f in os.listdir(folder)

                if f.lower().endswith(
                    (
                        ".mp4",
                        ".mov",
                        ".mkv",
                        ".avi"
                    )
                )
            ]

            self.video_count_label.setText(
                f"VIDEO FILES\n{len(videos)}"
            )

            if len(videos) > 0:

                self.status_label.setText(
                    "🟠\nVIDEO OK"
                )

            preview = "\n".join(
                [f"✓ {v}" for v in videos[:5]]
            )

            if len(videos) > 5:

                preview += f"\n+ {len(videos)-5} more"

            self.video_preview.setText(
                preview
            )

            self.video_folder_edit.setText(
                folder
            )

    def browse_music_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Music Folder"
        )

        if folder:
            
            songs = [

                f for f in os.listdir(folder)

                if f.lower().endswith(".mp3")
            ]

            self.music_count_label.setText(
                f"MUSIC FILES\n{len(songs)}"
            )

            preview = "\n".join(
                [f"✓ {s}" for s in songs[:5]]
            )

            if len(songs) > 5:

                preview += f"\n+ {len(songs)-5} more"

            self.music_preview.setText(
                preview
            )
            
            if len(songs) > 0:

                self.status_label.setText(
                    "🟢\nREADY"
                )

            self.music_folder_edit.setText(
                folder
            )

    def browse_output_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Output Folder"
        )

        if folder:

            self.output_folder_edit.setText(
                folder
            )
        
    def validate_fields(self):                

        errors = []

        if not self.video_folder_edit.text().strip():

            errors.append(
                "• Video Folder"
            )

        if not self.music_folder_edit.text().strip():

            errors.append(
                "• Music Folder"
            )

        if not self.output_folder_edit.text().strip():

            errors.append(
                "• Output Folder"
            )

        if errors:

            QMessageBox.warning(

                self,

                "Required Fields",

                "Lengkapi data berikut:\n\n"
                + "\n".join(errors)

            )

            return False

        return True
    
    def update_duration_preview(self):

        h = self.hour_spin.value()

        m = self.minute_spin.value()

        if h == 0 and m == 0:

            self.duration_label.setText(
                "DURATION\n-"
            )

        elif h > 0 and m > 0:

            self.duration_label.setText(
                f"DURATION\n{h}H {m}M"
            )

        elif h > 0:

            self.duration_label.setText(
                f"DURATION\n{h}H"
            )

        else:

            self.duration_label.setText(
                f"DURATION\n{m}M"
            )
    
    def start_generate(self):

        if not self.validate_fields():

            return

        if (

            self.hour_spin.value() == 0

            and

            self.minute_spin.value() == 0

        ):

            QMessageBox.warning(

                self,

                "Duration Error",

                "Target Duration tidak boleh 0"

            )

            return

        self.status_label.setText(
            "🔵\nRENDERING"
        )

        self.worker = VideoLooperWorker(

            video_folder=
            self.video_folder_edit.text(),

            music_folder=
            self.music_folder_edit.text(),

            output_folder=
            self.output_folder_edit.text(),

            hours=
            self.hour_spin.value(),

            minutes=
            self.minute_spin.value(),

            smooth_loop=
            self.smooth_loop_checkbox.isChecked(),

            mute_audio=
            self.mute_audio_checkbox.isChecked(),

            output_name=
            self.output_name_edit.text()
        )

        self.worker.finished.connect(
            self.generation_finished
        )
        
        try:

            self.main_window.log_page.stop_btn.clicked.disconnect()

        except:

            pass

        self.main_window.log_page.stop_btn.clicked.connect(
            self.stop_generate
        )

        try:

            self.main_window.stack.setCurrentWidget(
                self.main_window.log_page
            )

            self.main_window.log_page.stop_btn.show()

        except:

            pass

        self.worker.start()
    
    def reset_form(self):

        self.video_folder_edit.clear()

        self.music_folder_edit.clear()

        self.output_folder_edit.clear()

        self.output_name_edit.clear()

        self.hour_spin.setValue(0)

        self.minute_spin.setValue(0)

        self.smooth_loop_checkbox.setChecked(
            True
        )

        self.mute_audio_checkbox.setChecked(
            True
        )

    def generation_finished(

        self,

        success

    ):

        try:

            self.main_window.log_page.stop_btn.hide()

        except:

            pass

        if success:

            self.status_label.setText(
                "✅\nDONE"
            )

            try:

                self.main_window.log_page.add_log(
                    "[SUCCESS] VIDEO LOOPER COMPLETED"
                )

            except:

                pass

            self.reset_form()

        else:

            self.status_label.setText(
                "❌\nFAILED"
            )

    def stop_generate(self):

        try:

            self.worker.stop()
            
            self.status_label.setText(
                "⛔\nSTOPPED"
            )

            try:

                self.main_window.log_page.add_log(
                    "[STOPPED] USER CANCELLED PROCESS"
                )

                self.main_window.log_page.stop_btn.hide()

            except:

                pass

        except:

            pass
        