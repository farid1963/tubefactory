import os
import re
import random
from collections import Counter

from core.excel_generator import (
    generate_playlist_excel
)
from PySide6.QtCore import Qt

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
    QSpinBox,
    QMessageBox
)

from components.sidebar import Sidebar


class AutoPage(QWidget):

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

        title = QLabel(
            "EXCEL GENERATOR"
        )

        title.setStyleSheet("""
            font-size:34px;
            font-weight:bold;
            color:#d4af37;
        """)

        subtitle = QLabel(
            "Generate playlist Excel otomatis untuk Music Video Factory"
        )

        subtitle.setStyleSheet("""
            color:#aaaaaa;
            font-size:14px;
        """)

        content_layout.addWidget(title)
        content_layout.addWidget(subtitle)
        
        # ======================
        # MUSIC STATS
        # ======================

        # ======================
        # STATS DASHBOARD
        # ======================

        stats_layout = QHBoxLayout()

        card_style = """
        QFrame{
            background:#151515;
            border:1px solid #2d2d2d;
            border-radius:10px;
        }
        """

        def create_stat_card(title, value="-"):

            card = QFrame()
            card.setStyleSheet(card_style)

            layout = QVBoxLayout()

            title_label = QLabel(title)

            title_label.setStyleSheet("""
                color:#aaaaaa;
                font-size:11px;
                font-weight:bold;
            """)

            value_label = QLabel(str(value))

            value_label.setStyleSheet("""
                color:#d4af37;
                font-size:24px;
                font-weight:bold;
            """)

            title_label.setAlignment(Qt.AlignCenter)
            value_label.setAlignment(Qt.AlignCenter)

            layout.addWidget(title_label)
            layout.addWidget(value_label)

            card.setLayout(layout)

            return card, value_label

        total_card, self.total_mp3_label = create_stat_card(
            "TOTAL MP3"
        )

        unique_card, self.unique_mp3_label = create_stat_card(
            "UNIQUE MP3"
        )

        duplicate_card, self.duplicate_mp3_label = create_stat_card(
            "DUPLICATE"
        )

        album_card, self.possible_album_label = create_stat_card(
            "ALBUMS"
        )

        stats_layout.addWidget(total_card)
        stats_layout.addWidget(unique_card)
        stats_layout.addWidget(duplicate_card)
        stats_layout.addWidget(album_card)

        content_layout.addLayout(stats_layout)

        # ======================
        # AUTO FACTORY CARD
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
            "📊 PLAYLIST EXCEL GENERATOR"
        )   

        factory_title.setStyleSheet("""
            color:#d4af37;
            font-size:18px;
            font-weight:bold;
        """)

        factory_desc = QLabel(
            "Generate playlist album otomatis dari folder lagu MP3"
        )

        factory_desc.setStyleSheet("""
            color:#cccccc;
        """)

        info = QLabel(
            "✓ Auto Playlist    ✓ Auto Album Builder    ✓ Random Song Distribution"
        )

        info.setStyleSheet("""
            color:#d4af37;
            font-size:13px;
        """)

        status = QLabel(
            "Status : READY"
        )

        status.setStyleSheet("""
            color:#00cc66;
            font-weight:bold;
        """)

        factory_layout.addWidget(factory_title)
        factory_layout.addWidget(factory_desc)
        factory_layout.addWidget(info)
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
        # MUSIC FOLDER
        # ======================

        music_card = QFrame()
        music_card.setStyleSheet(card_style)

        music_layout = QVBoxLayout()

        music_title = QLabel("Music Folder")

        self.music_edit = QLineEdit()

        music_btn = QPushButton("Browse")

        row1 = QHBoxLayout()
        row1.addWidget(self.music_edit)
        row1.addWidget(music_btn)

        music_layout.addWidget(music_title)
        music_layout.addLayout(row1)

        music_card.setLayout(music_layout)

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
        
        name_card = QFrame()
        name_card.setStyleSheet(card_style)

        name_layout = QVBoxLayout()

        name_title = QLabel(
            "Output Name"
        )

        self.output_name = QLineEdit()

        self.output_name.setText(
            "playlist"
        )

        name_layout.addWidget(name_title)
        name_layout.addWidget(
            self.output_name
        )

        name_card.setLayout(name_layout)

        # ======================
        # JUMLAH ALBUM
        # ======================

        album_card = QFrame()
        album_card.setStyleSheet(card_style)

        album_layout = QVBoxLayout()

        album_title = QLabel("Jumlah Album")

        self.album_count = QSpinBox()

        self.album_count.setMinimum(1)
        self.album_count.setMaximum(10000)
        self.album_count.setValue(0)
        
        song_title = QLabel(
            "Songs Per Album"
        )

        self.song_per_album = QSpinBox()

        self.song_per_album.setMinimum(1)
        self.song_per_album.setMaximum(0)

        self.song_per_album.setValue(0)

        album_layout.addWidget(song_title)
        album_layout.addWidget(
            self.song_per_album
        )

        album_info = QLabel(
            "Album akan dibuat otomatis"
        )

        album_info.setStyleSheet("""
            color:#aaaaaa;
        """)

        album_layout.addWidget(album_title)
        album_layout.addWidget(self.album_count)
        album_layout.addWidget(album_info)

        album_card.setLayout(album_layout)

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

        self.anti_song = QCheckBox(
            "Anti Duplicate Song In Album"
        )

        self.shuffle_song = QCheckBox(
            "Shuffle Songs"
        )

        self.random_distribution = QCheckBox(
            "Random Distribution"
        )
        
        self.rename_mp3 = QCheckBox(
            "Rename MP3 Files"
        )
        
        self.remove_duplicate = QCheckBox(
            "Remove Duplicate MP3 Files"
        )

        self.remove_duplicate.setChecked(False)

        self.rename_mp3.setChecked(False)

        for item in [
            self.anti_song,
            self.shuffle_song,
            self.random_distribution
        ]:
            item.setChecked(True)

        option_layout.addWidget(option_title)
        option_layout.addWidget(
            self.anti_song
        )

        option_layout.addWidget(
            self.shuffle_song
        )

        option_layout.addWidget(
            self.random_distribution
        )
        
        option_layout.addWidget(
            self.rename_mp3
        )
        
        option_layout.addWidget(
            self.remove_duplicate
        )

        option_card.setLayout(option_layout)

        # ======================
        # GRID POSITIONS
        # ======================

        grid.addWidget(music_card, 0, 0)
        grid.addWidget(album_card, 0, 1)

        grid.addWidget(output_card, 1, 0)
        grid.addWidget(option_card, 1, 1)

        grid.addWidget(name_card, 2, 0)

        content_layout.addLayout(grid)

        # ======================
        # START BUTTON
        # ======================

        self.generate_btn = QPushButton(
            "📊 GENERATE EXCEL"
        )

        self.generate_btn.setMinimumHeight(65)

        content_layout.addWidget(
            self.generate_btn
        )

        content.setLayout(content_layout)

        root.addWidget(content)

        self.setLayout(root)

        # EVENTS

        music_btn.clicked.connect(
            self.select_music
        )

        output_btn.clicked.connect(
            self.select_output
        )

        self.song_per_album.valueChanged.connect(
            self.scan_music_folder
        )
        
        self.generate_btn.clicked.connect(
            self.generate_excel
        )

    def select_music(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Pilih Folder Music"
        )

        if folder:
            self.music_edit.setText(folder)
            
            self.scan_music_folder()
    
    def scan_music_folder(self):

        folder = self.music_edit.text().strip()

        if not os.path.exists(folder):

            self.total_mp3_label.setText(
                "📁 Total MP3 : -"
            )

            self.unique_mp3_label.setText(
                "🎵 Unique MP3 : -"
            )

            self.duplicate_mp3_label.setText(
                "🔁 Duplicate MP3 : -"
            )

            self.possible_album_label.setText(
                "📀 Possible Albums : -"
            )

            return

        songs = []

        for file in os.listdir(folder):

            if file.lower().endswith(
                (
                    ".mp3",
                    ".wav",
                    ".flac",
                    ".m4a"
                )
            ):

                songs.append(file)

        total_mp3 = len(songs)

        names = [

            os.path.splitext(f)[0].lower()

            for f in songs
        ]

        counter = Counter(names)

        duplicate_mp3 = sum(

            count - 1

            for count in counter.values()

            if count > 1

        )

        unique_mp3 = len(counter)

        songs_per_album = (
            self.song_per_album.value()
        )

        possible_albums = 0

        if songs_per_album > 0:

            possible_albums = (
                unique_mp3 //
                songs_per_album
            )

        self.total_mp3_label.setText(
            str(total_mp3)
        )

        self.unique_mp3_label.setText(
            str(unique_mp3)
        )

        self.duplicate_mp3_label.setText(
            str(duplicate_mp3)
        )

        self.possible_album_label.setText(
            str(possible_albums)
        )
    
    def clean_song_name(self, filename):

        name = os.path.splitext(
            filename
        )[0]

        name = re.sub(
            r'^\d+[\s._-]*',
            '',
            name
        )

        remove_words = [

            "official",
            "audio",
            "lyrics",
            "lyric",
            "hd",
            "hq",
            "final",
            "remastered",
            "remaster",
            "v2",
            "v3",
            "v4"

        ]

        for word in remove_words:

            name = re.sub(
                rf'\b{word}\b',
                '',
                name,
                flags=re.IGNORECASE
            )

        name = name.replace(
            "_",
            " "
        )

        name = name.replace(
            "-",
            " "
        )

        name = re.sub(
            r'\s+',
            ' ',
            name
        )

        name = re.sub(
            r'[\"\'“”‘’]',
            '',
            name
        )

        name = re.sub(
            r'[()]',
            '',
            name
        )

        return name.strip().title()
    
    def rename_music_files(self):

        folder = self.music_edit.text().strip()

        if not os.path.exists(folder):
            return

        for file in os.listdir(folder):

            if not file.lower().endswith(
                (
                    ".mp3",
                    ".wav",
                    ".flac",
                    ".m4a"
                )
            ):
                continue

            ext = os.path.splitext(
                file
            )[1]

            new_name = (
                self.clean_song_name(file)
                + ext
            )

            old_path = os.path.join(
                folder,
                file
            )

            new_path = os.path.join(
                folder,
                new_name
            )

            if old_path == new_path:
                continue

            try:

                if not os.path.exists(
                    new_path
                ):

                    os.rename(
                        old_path,
                        new_path
                    )

                    print(
                        f"[RENAME] {file} -> {new_name}"
                    )

            except Exception as e:

                print(
                    f"[RENAME ERROR] {e}"
                )
                
    def remove_duplicate_files(self):

        folder = self.music_edit.text().strip()

        if not os.path.exists(folder):
            return

        duplicate_folder = os.path.join(
            folder,
            "duplicates"
        )

        os.makedirs(
            duplicate_folder,
            exist_ok=True
        )

        seen = {}

        for file in os.listdir(folder):

            if not file.lower().endswith(
                (
                    ".mp3",
                    ".wav",
                    ".flac",
                    ".m4a"
                )
            ):
                continue

            clean_name = self.clean_song_name(
                file
            ).lower()

            full_path = os.path.join(
                folder,
                file
            )

            if clean_name in seen:

                new_path = os.path.join(
                    duplicate_folder,
                    file
                )

                try:

                    os.rename(
                        full_path,
                        new_path
                    )

                    print(
                        f"[DUPLICATE] {file}"
                    )

                except Exception as e:

                    print(
                        f"[DUPLICATE ERROR] {e}"
                    )

            else:

                seen[clean_name] = file
    
    def select_output(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Pilih Folder Output"
        )

        if folder:
            self.output_edit.setText(folder)
            
    def reset_form(self):

        self.music_edit.clear()

        self.output_edit.clear()

        self.output_name.setText(
            "playlist"
        )

        self.total_mp3_label.setText("0")

        self.unique_mp3_label.setText("0")

        self.duplicate_mp3_label.setText("0")

        self.possible_album_label.setText("0")

        self.song_per_album.setValue(0)

        self.album_count.setValue(0)

        self.rename_mp3.setChecked(False)

    def generate_excel(self):

        music_folder = (
            self.music_edit.text().strip()
        )

        output_folder = (
            self.output_edit.text().strip()
        )

        output_name = (
            self.output_name.text().strip()
        )
        
        errors = []

        if not self.music_edit.text().strip():

            errors.append(
                "• Music Folder"
            )

        if not self.output_edit.text().strip():

            errors.append(
                "• Output Folder"
            )

        if not self.output_name.text().strip():

            errors.append(
                "• Output Name"
            )

        if self.song_per_album.value() <= 0:

            errors.append(
                "• Songs Per Album"
            )

        if self.album_count.value() <= 0:

            errors.append(
                "• Jumlah Album"
            )

        if errors:

            QMessageBox.warning(

                self,

                "Required Fields",

                "Lengkapi data berikut:\n\n"
                + "\n".join(errors)

            )

            return

        if not output_name:
            output_name = "playlist"
        
        if self.rename_mp3.isChecked():

            self.rename_music_files()

            self.scan_music_folder()
            
        if self.remove_duplicate.isChecked():

            self.remove_duplicate_files()

            self.scan_music_folder()

        generate_playlist_excel(
            music_folder=music_folder,
            output_folder=output_folder,
            output_name=output_name,
            album_count=self.album_count.value(),
            songs_per_album=self.song_per_album.value(),
            shuffle_songs=self.shuffle_song.isChecked()
        )

        print(
            "PLAYLIST EXCEL CREATED"
        )
        
        self.reset_form()
        
        try:

            self.main_window.stack.setCurrentWidget(
                self.main_window.log_page
            )

            self.main_window.log_page.add_log(
                "[SUCCESS] Playlist Excel Created"
            )

        except:
            pass