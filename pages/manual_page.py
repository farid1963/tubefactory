from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLineEdit,
    QFileDialog,
    QFrame,
    QCheckBox,
    QRadioButton,
    QMessageBox
)

from components.sidebar import Sidebar
from pages.settings_manager import load_settings
import openpyxl


class ManualPage(QWidget):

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

        content = QWidget()
        content_layout = QVBoxLayout()

        # HEADER

        title = QLabel("ALBUM FACTORY PRO")

        title.setStyleSheet("""
            font-size:34px;
            font-weight:bold;
            color:#d4af37;
        """)

        subtitle = QLabel(
            "Generate Video Album menggunakan Master Excel"
        )

        subtitle.setStyleSheet("""
            color:#aaaaaa;
            font-size:14px;
        """)

        
        content_layout.addWidget(title)
        content_layout.addWidget(subtitle)

        # ======================
        # STATS
        # ======================

        stats_frame = QFrame()

        stats_frame.setStyleSheet("""
        QFrame{
            background:#151515;
            border:1px solid #d4af37;
            border-radius:10px;
        }
        """)

        stats_layout = QHBoxLayout()

        self.album_count_label = QLabel(
            "📀 Album : 0"
        )

        self.song_count_label = QLabel(
            "🎵 Lagu : 0"
        )

        self.status_label = QLabel(
            "⚪ MENUNGGU EXCEL"
        )

        for lbl in [
            self.album_count_label,
            self.song_count_label,
            self.status_label
        ]:

            lbl.setStyleSheet("""
                color:#d4af37;
                font-size:14px;
                font-weight:bold;
            """)

            stats_layout.addWidget(lbl)

        stats_frame.setLayout(
            stats_layout
        )

        content_layout.addWidget(
            stats_frame
        )

        # ======================
        # PLAYLIST FACTORY CARD
        # ======================

        factory_card = QFrame()

        factory_card.setStyleSheet("""
        QFrame{
            background:#151515;
            border:1px solid #d4af37;
            border-radius:12px;
        }
        """)

        factory_layout = QVBoxLayout()

        factory_title = QLabel(
            "🎵 PLAYLIST FACTORY PRO"
        )

        factory_title.setStyleSheet("""
            color:#d4af37;
            font-size:18px;
            font-weight:bold;
        """)

        factory_desc = QLabel(
            "Generate Music Video Factory menggunakan Excel Playlist"
        )

        factory_desc.setStyleSheet("""
            color:#cccccc;
        """)

        factory_layout.addWidget(factory_title)
        factory_layout.addWidget(factory_desc)

        info = QLabel(
            "✓ MP3 Generator    ✓ MP4 Generator    ✓ Random Thumbnail    ✓ Random Effect Engine"
        )

        info.setStyleSheet("""
            color:#d4af37;
            font-size:13px;
        """)

        factory_layout.addWidget(info)

        status = QLabel(
            "🟢 SYSTEM READY"
        )

        status.setStyleSheet("""
            color:#00cc66;
            font-size:14px;
            font-weight:bold;
        """)

        factory_layout.addWidget(status)

        factory_card.setLayout(factory_layout)

        content_layout.addWidget(factory_card)

        # ======================
        # GRID
        # ======================

        grid = QGridLayout()
        grid.setHorizontalSpacing(20)
        grid.setVerticalSpacing(20)

        card_style = """
        QFrame{
            background:#151515;
            border:1px solid #2d2d2d;
            border-radius:12px;
        }
        """

        # ======================
        # EXCEL
        # ======================

        excel_card = QFrame()
        excel_card.setStyleSheet(card_style)

        excel_layout = QVBoxLayout()

        excel_title = QLabel("Excel Playlist")

        self.excel_edit = QLineEdit()

        excel_btn = QPushButton("Browse")

        row1 = QHBoxLayout()
        row1.addWidget(self.excel_edit)
        row1.addWidget(excel_btn)

        excel_layout.addWidget(excel_title)
        excel_layout.addLayout(row1)

        excel_card.setLayout(
           excel_layout
        )

        # ======================
        # MUSIC FOLDER
        # ======================

        music_card = QFrame()
        music_card.setStyleSheet(card_style)

        music_layout = QVBoxLayout()

        music_title = QLabel(
            "Folder Lagu MP3"
        )

        self.music_edit = QLineEdit()

        music_btn = QPushButton(
            "Browse"
        )

        music_row = QHBoxLayout()

        music_row.addWidget(
            self.music_edit
        )

        music_row.addWidget(
            music_btn
        )

        music_layout.addWidget(
            music_title
        )

        music_layout.addLayout(
            music_row
        )

        music_card.setLayout(
            music_layout
        )

        # ======================
        # THUMBNAIL
        # ======================

        thumb_card = QFrame()
        thumb_card.setStyleSheet(card_style)

        thumb_layout = QVBoxLayout()

        thumb_title = QLabel("Thumbnail Folder")

        self.thumb_edit = QLineEdit()

        thumb_btn = QPushButton("Browse")

        row2 = QHBoxLayout()
        row2.addWidget(self.thumb_edit)
        row2.addWidget(thumb_btn)

        thumb_layout.addWidget(thumb_title)
        thumb_layout.addLayout(row2)

        thumb_card.setLayout(thumb_layout)

        # ======================
        # OUTPUT
        # ======================

        output_card = QFrame()
        output_card.setStyleSheet(card_style)

        output_layout = QVBoxLayout()

        output_title = QLabel("Output Folder")

        self.output_edit = QLineEdit()

        output_btn = QPushButton("Browse")

        row3 = QHBoxLayout()
        row3.addWidget(self.output_edit)
        row3.addWidget(output_btn)

        output_layout.addWidget(output_title)
        output_layout.addLayout(row3)

        output_card.setLayout(output_layout)

        # ======================
        # RESOLUTION
        # ======================

        resolution_card = QFrame()
        resolution_card.setStyleSheet(card_style)

        resolution_layout = QVBoxLayout()

        resolution_title = QLabel("Resolution")

        self.landscape = QRadioButton(
            "Landscape 1920x1080"
        )

        self.portrait = QRadioButton(
            "Portrait 1080x1920"
        )

        self.landscape.setChecked(True)

        resolution_layout.addWidget(resolution_title)
        resolution_layout.addWidget(self.landscape)
        resolution_layout.addWidget(self.portrait)

        resolution_card.setLayout(resolution_layout)

        # ======================
        # OPTIONS
        # ======================

        option_card = QFrame()
        option_card.setStyleSheet(card_style)

        option_layout = QVBoxLayout()

        option_title = QLabel("Options")

        option_title.setStyleSheet("""
            color:#d4af37;
            font-weight:bold;
        """)

        self.random_effect = QCheckBox(
            "Random Effect Engine"
        )

        self.random_effect.setChecked(True)

        self.spectrum_checkbox = QCheckBox(
            "Spectrum"
        )

        self.particle_checkbox = QCheckBox(
            "Particle"
        )

        self.lyrics_checkbox = QCheckBox(
            "Lyrics"
        )

        self.seo_checkbox = QCheckBox(
            "AI SEO Engine"
        )
        
        self.ai_thumb_checkbox = QCheckBox(
            "AI Thumbnail"
        )

        self.particle_checkbox.setChecked(True)

        self.random_effect.setChecked(True)

        self.spectrum_checkbox.setChecked(False)

        self.lyrics_checkbox.setChecked(False)

        self.seo_checkbox.setChecked(False)
        
        self.ai_thumb_checkbox.setChecked(False)

        option_layout.addWidget(
            self.particle_checkbox
        )

        option_layout.addWidget(
            self.random_effect
        )

        option_layout.addWidget(
            self.spectrum_checkbox
        )

        option_layout.addWidget(
            self.lyrics_checkbox
        )

        option_layout.addWidget(
            self.ai_thumb_checkbox
        )

        option_layout.addWidget(
            self.seo_checkbox
        )

        option_card.setLayout(option_layout)

        # ======================
        # GRID POSITIONS
        # ======================

        grid.addWidget(excel_card, 0, 0)
        grid.addWidget(resolution_card, 0, 1)

        grid.addWidget(music_card, 1, 0)
        grid.addWidget(option_card, 1, 1)

        grid.addWidget(thumb_card, 2, 0)

        grid.addWidget(output_card, 3, 0, 1, 2)

        content_layout.addLayout(grid)

        # ======================
        # GENERATE
        # ======================

        button_row = QHBoxLayout()

        self.generate_btn = QPushButton(
            "🚀 START GENERATION"
        )

        self.stop_btn = QPushButton(
            "⛔ STOP PROCESS"
        )

        self.generate_btn.setMinimumHeight(65)
        self.stop_btn.setMinimumHeight(65)

        self.generate_btn.setStyleSheet("""
        QPushButton{
            background:#d4af37;
            color:black;
            font-size:14px;
            font-weight:bold;
            border-radius:10px;
        }

        QPushButton:hover{
            background:#e6c35c;
        }
        """)

        self.stop_btn.setStyleSheet("""
        QPushButton{
            background:#cc3333;
            color:white;
            font-size:14px;
            font-weight:bold;
            border-radius:10px;
        }

        QPushButton:hover{
            background:#dd4444;
        }
        """)

        button_row.addWidget(
            self.generate_btn
        )

        content_layout.addLayout(
            button_row
        )

        content.setLayout(content_layout)

        root.addWidget(content)

        self.setLayout(root)
        
        # LOAD SETTINGS

        try:

            settings = load_settings()

            self.music_edit.setText(
                settings.get(
                    "music_folder",
                    ""
                )
            )

            self.thumb_edit.setText(
                settings.get(
                    "thumbnail_folder",
                    ""
                )
            )

            self.output_edit.setText(
                settings.get(
                    "output_folder",
                    ""
                )
            )

        except:

            pass

        # EVENTS

        excel_btn.clicked.connect(
            self.select_excel
        )

        music_btn.clicked.connect(
            self.select_music
        )

        thumb_btn.clicked.connect(
            self.select_thumb
        )

        output_btn.clicked.connect(
            self.select_output
        )
        
    def validate_fields(self):

        errors = []

        if not self.excel_edit.text().strip():

            errors.append(
                "• Excel Playlist"
            )

        if not self.music_edit.text().strip():

            errors.append(
                "• Folder Lagu MP3"
            )

        if (
            not self.ai_thumb_checkbox.isChecked()
            and
            not self.thumb_edit.text().strip()
        ):

            errors.append(
                "• Thumbnail Folder"
            )

        if not self.output_edit.text().strip():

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
        
    def reset_form(self):

        settings = load_settings()

        self.excel_edit.clear()

        self.music_edit.setText(
            settings.get(
                "music_folder",
                ""
            )
        )

        self.thumb_edit.setText(
            settings.get(
                "thumbnail_folder",
                ""
            )
        )

        self.output_edit.setText(
            settings.get(
                "output_folder",
                ""
            )
        )

        self.album_count_label.setText(
            "📀 Album : 0"
        )

        self.song_count_label.setText(
            "🎵 Lagu : 0"
        )

        self.status_label.setText(
            "⚪ MENUNGGU EXCEL"
        )

        self.landscape.setChecked(True)
        
        self.ai_thumb_checkbox.setChecked(False)

        self.particle_checkbox.setChecked(True)

        self.random_effect.setChecked(True)

        self.spectrum_checkbox.setChecked(False)

        self.lyrics_checkbox.setChecked(False)

        self.seo_checkbox.setChecked(False)

    def select_excel(self):

        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Pilih Excel",
            "",
            "Excel Files (*.xlsx *.xls)"
        )

        if not file_name:
            return

        self.excel_edit.setText(
            file_name
        )

        try:

            wb = openpyxl.load_workbook(
                file_name,
                data_only=True
            )

            ws = wb.active

            total_album = 0
            total_song = 0

            album_title = ws.cell(
                row=1,
                column=2
            ).value

            if album_title:

                total_album = 1

            for row in range(7, ws.max_row + 1):

                song = ws.cell(
                    row=row,
                    column=2
                ).value

                if song:

                    total_song += 1

            self.album_count_label.setText(
                f"📀 Album : {total_album}"
            )

            self.song_count_label.setText(
                f"🎵 Lagu : {total_song}"
            )

            self.status_label.setText(
                "✅ READY"
            )

        except Exception:

            self.album_count_label.setText(
                "📀 Album : 0"
            )

            self.song_count_label.setText(
                "🎵 Lagu : 0"
            )

            self.status_label.setText(
                "❌ FORMAT EXCEL SALAH"
            )

    def select_music(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Pilih Folder Lagu MP3"
        )

        if folder:
            self.music_edit.setText(folder)

    def select_thumb(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Pilih Folder Thumbnail"
        )

        if folder:
            self.thumb_edit.setText(folder)

    def select_output(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Pilih Folder Output"
        )

        if folder:
            self.output_edit.setText(folder)