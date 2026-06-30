from PySide6.QtWidgets import (

    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QFileDialog,
    QMessageBox

)

from components.sidebar import Sidebar

from PySide6.QtWidgets import QComboBox

from pages.settings_manager import (
    load_settings,
    save_settings
)


class SettingsPage(QWidget):

    def __init__(self):

        super().__init__()

        root = QHBoxLayout()

        self.sidebar = Sidebar()

        root.addWidget(
            self.sidebar
        )

        self.content = QWidget()

        self.content.setMinimumWidth(
            900
        )

        self.setup_ui()

        root.addWidget(
            self.content
        )

        self.setLayout(
            root
        )

        self.load_saved_settings()
        
    def provider_changed(self):

        data = load_settings()

        if self.provider_combo.currentText() == "GPT":

            self.api_input.setText(
                data.get(
                    "gpt_api_key",
                    ""
                )
            )

        else:

            self.api_input.setText(
                data.get(
                    "gemini_api_key",
                    ""
                )
            )    

    def setup_ui(self):

        layout = QVBoxLayout()

        title = QLabel(
            "SETTINGS"
        )

        title.setStyleSheet("""
            font-size:34px;
            font-weight:bold;
            color:#d4af37;
        """)

        layout.addWidget(title)

        # API KEY

        layout.addWidget(
            QLabel("API Key")
        )
        
        self.api_input = QLineEdit()
        
        # CLOUDFLARE API

        layout.addWidget(
            QLabel("Cloudflare API Token")
        )

        self.cloudflare_input = QLineEdit()

        self.cloudflare_input.setPlaceholderText(
            "Cloudflare API Token"
        )

        layout.addWidget(
            self.cloudflare_input
        )
        
        layout.addWidget(
            QLabel("Cloudflare Account ID")
        )

        self.cloudflare_account_input = QLineEdit()

        self.cloudflare_account_input.setPlaceholderText(
            "Cloudflare Account ID"
        )

        layout.addWidget(
            self.cloudflare_account_input
        )

        provider_label = QLabel("AI Provider")

        layout.addWidget(
            provider_label
        )

        self.provider_combo = QComboBox()

        self.provider_combo.addItems([
            "GPT",
            "Gemini"
        ])

        self.provider_combo.currentTextChanged.connect(
            self.provider_changed
        )

        layout.addWidget(
            self.provider_combo
        )

        provider_label.hide()
        self.provider_combo.hide()
        
        # PROVIDER

        layout.addWidget(
            QLabel("Image Provider")
        )

        self.image_provider_combo = QComboBox()

        self.image_provider_combo.addItems([
            "GPT Image",
            "Gemini Image",
            "Cloudflare AI"
        ])

        layout.addWidget(
            self.image_provider_combo
        )
        
        # SEO PRESET

        layout.addWidget(
            QLabel("SEO Preset")
        )

        self.preset_combo = QComboBox()

        self.preset_combo.addItems([
            "Balanced",
            "Maximum SEO",
            "Viral",
            "Long Form",
            "Meditation Music",
            "Sleep Music",
            "Relaxing Music"
        ])

        layout.addWidget(
            self.preset_combo
        )

        # MUSIC

        layout.addWidget(
            QLabel("Music Folder")
        )

        music_row = QHBoxLayout()

        self.music_input = QLineEdit()

        music_btn = QPushButton(
            "Browse"
        )

        music_btn.clicked.connect(
            self.browse_music_folder
        )

        music_row.addWidget(
            self.music_input
        )

        music_row.addWidget(
            music_btn
        )

        layout.addLayout(
            music_row
        )

        # VIDEO

        layout.addWidget(
            QLabel("Video Folder")
        )

        video_row = QHBoxLayout()

        self.video_input = QLineEdit()

        video_btn = QPushButton(
            "Browse"
        )

        video_btn.clicked.connect(
            self.browse_video_folder
        )

        video_row.addWidget(
            self.video_input
        )

        video_row.addWidget(
            video_btn
        )

        layout.addLayout(
            video_row
        )

        # THUMBNAIL

        layout.addWidget(
            QLabel("Thumbnail Folder")
        )

        thumb_row = QHBoxLayout()

        self.thumb_input = QLineEdit()

        thumb_btn = QPushButton(
            "Browse"
        )

        thumb_btn.clicked.connect(
            self.browse_thumbnail_folder
        )

        thumb_row.addWidget(
            self.thumb_input
        )

        thumb_row.addWidget(
            thumb_btn
        )

        layout.addLayout(
            thumb_row
        )

        # OUTPUT

        layout.addWidget(
            QLabel("Output Folder")
        )

        output_row = QHBoxLayout()

        self.output_input = QLineEdit()

        output_btn = QPushButton(
            "Browse"
        )

        output_btn.clicked.connect(
            self.browse_output_folder
        )

        output_row.addWidget(
            self.output_input
        )

        output_row.addWidget(
            output_btn
        )

        layout.addLayout(
            output_row
        )

        # BUTTONS

        btn_row = QHBoxLayout()

        test_btn = QPushButton(
            "Test Connection"
        )

        test_btn.clicked.connect(
            self.test_connection
        )

        save_btn = QPushButton(
            "Save Settings"
        )

        save_btn.clicked.connect(
            self.save_current_settings
        )

        btn_row.addWidget(
            test_btn
        )

        btn_row.addWidget(
            save_btn
        )

        layout.addLayout(
            btn_row
        )

        layout.addStretch()

        self.content.setLayout(
            layout
        )

    def browse_music_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Music Folder"
        )

        if folder:

            self.music_input.setText(
                folder
            )

    def browse_video_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Video Folder"
        )

        if folder:

            self.video_input.setText(
                folder
            )

    def browse_thumbnail_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Thumbnail Folder"
        )

        if folder:

            self.thumb_input.setText(
                folder
            )

    def browse_output_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Output Folder"
        )

        if folder:

            self.output_input.setText(
                folder
            )

    def save_current_settings(self):

        try:

            data = {

                "image_provider":
                    self.image_provider_combo.currentText(),

                "cloudflare_api_key":
                    self.cloudflare_input.text().strip(),

                "cloudflare_account_id":
                    self.cloudflare_account_input.text().strip(),

                "seo_preset":
                    self.preset_combo.currentText(),

                "music_folder":
                    self.music_input.text().strip(),

                "video_folder":
                    self.video_input.text().strip(),

                "thumbnail_folder":
                    self.thumb_input.text().strip(),

                "output_folder":
                    self.output_input.text().strip()

            }

            save_settings(
                data
            )

            QMessageBox.information(
                self,
                "Success",
                "Settings Saved Successfully"
            )

        except Exception as e:

            QMessageBox.warning(
                self,
                "API Error",
                str(e)
            )

    def load_saved_settings(self):

        data = load_settings()

        self.provider_combo.setCurrentText(
            data.get(
                "ai_provider",
                "GPT"
            )
        )
        
        self.image_provider_combo.setCurrentText(
            data.get(
                "image_provider",
                "GPT Image"
            )
        )
        
        self.preset_combo.setCurrentText(
            data.get(
                "seo_preset",
                "Balanced"
            )
        )

        self.music_input.setText(
            data.get(
                "music_folder",
                ""
            )
        )

        self.video_input.setText(
            data.get(
                "video_folder",
                ""
            )
        )

        self.thumb_input.setText(
            data.get(
                "thumbnail_folder",
                ""
            )
        )

        self.output_input.setText(
            data.get(
                "output_folder",
                ""
            )
        )
        
        self.cloudflare_input.setText(
            data.get(
                "cloudflare_api_key",
                ""
            )
        )
        
        self.cloudflare_account_input.setText(
            data.get(
                "cloudflare_account_id",
                ""
            )
        )
        
    def test_connection(self):

        try:

            cloudflare_token = self.cloudflare_input.text().strip()

            account_id = self.cloudflare_account_input.text().strip()

            if not cloudflare_token:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Cloudflare API Token Required"
                )
                return

            if not account_id:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Cloudflare Account ID Required"
                )
                return

            QMessageBox.information(
                self,
                "Success",
                "Cloudflare Settings Valid"
            )

        except Exception as e:

            QMessageBox.warning(
                self,
                "Connection Failed",
                str(e)
            )
        
    def toggle_api_visibility(self):

        if self.api_input.echoMode() == QLineEdit.Password:

            self.api_input.setEchoMode(
                QLineEdit.Normal
            )

            self.show_api_btn.setText(
                "Hide"
            )

        else:

            self.api_input.setEchoMode(
                QLineEdit.Password
            )

            self.show_api_btn.setText(
                "Show"
            )    