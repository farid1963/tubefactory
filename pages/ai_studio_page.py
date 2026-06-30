from PySide6.QtWidgets import (

    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QRadioButton,
    QCheckBox,
    QComboBox,
    QLineEdit,
    QFileDialog,
    QButtonGroup

)
import pandas as pd
from components.sidebar import Sidebar

from pages.settings_manager import (
    load_settings
)

from pages.ai_engine import (
    generate_seo,
    generate_thumbnail_title_ai,
    generate_thumbnail_image,
    add_thumbnail_text
)

from pages.ai_studio_worker import AIStudioWorker

class AIStudioPage(QWidget):

    def __init__(self):

        super().__init__()

        root = QHBoxLayout()

        self.sidebar = Sidebar()

        root.addWidget(
            self.sidebar
        )

        self.content = QWidget()

        self.setup_ui()

        self.load_default_settings()

        root.addWidget(
            self.content
        )

        self.setLayout(
            root
        )

    def setup_ui(self):

        layout = QVBoxLayout()

        title = QLabel(
            "AI STUDIO"
        )

        title.setStyleSheet("""
            font-size:34px;
            font-weight:bold;
            color:#d4af37;
        """)

        layout.addWidget(
            title
        )

        # =====================
        # HEADER STATS
        # =====================

        stats_row = QHBoxLayout()

        self.source_card = QLabel(
            "📝 Manual"
        )

        self.generate_card = QLabel(
            "⚡ SEO+THUMB"
        )

        self.status_card = QLabel(
            "⚪ READY"
        )

        card_style = """
        QLabel{
            background:#151515;
            border:1px solid #d4af37;
            border-radius:12px;
            padding:16px;
            color:#d4af37;
            font-size:16px;
            font-weight:bold;
        }
        """

        self.source_card.setStyleSheet(
            card_style
        )

        self.generate_card.setStyleSheet(
            card_style
        )

        self.status_card.setStyleSheet(
            card_style
        )

        stats_row.addWidget(
            self.source_card
        )

        stats_row.addWidget(
            self.generate_card
        )

        stats_row.addWidget(
            self.status_card
        )

        layout.addLayout(
            stats_row
        )

        # =====================
        # AI STUDIO PRO
        # =====================

        ai_title = QLabel(
            "🤖 AI STUDIO PRO"
        )

        ai_title.setStyleSheet("""
        background:#151515;
        border:1px solid #d4af37;
        border-radius:12px;
        padding:8px;
        font-size:16px;
        font-weight:bold;
        color:#d4af37;
        """)

        layout.addWidget(
            ai_title
        )

        ai_desc = QLabel(
            "Generate SEO & Thumbnail menggunakan OpenAI"
        )

        ai_desc.setStyleSheet("""
        background:#151515;
        border-left:1px solid #d4af37;
        border-right:1px solid #d4af37;
        padding:4px;
        """)

        layout.addWidget(
            ai_desc
        )

        ai_feature = QLabel(
            "✓ SEO Title Generator     "
            "✓ SEO Description Generator     "
            "✓ SEO Hashtag Generator     "
            "✓ Thumbnail Prompt Generator     "
            "✓ Excel Batch Mode"
        )

        ai_feature.setStyleSheet("""
        background:#151515;
        border-left:1px solid #d4af37;
        border-right:1px solid #d4af37;
        padding:4px;
        color:white;
        """)

        layout.addWidget(
            ai_feature
        )

        ai_status = QLabel(
            "🟢 SYSTEM READY"
        )

        ai_status.setStyleSheet("""
        background:#151515;
        border:1px solid #d4af37;
        padding:4px;
        font-weight:bold;
        color:#00ff66;
        """)

        layout.addWidget(
            ai_status
        )

        # =====================
        # SOURCE
        # =====================

        layout.addWidget(
            QLabel("Source")
        )

        self.manual_radio = QRadioButton(
            "Manual Keyword"
        )

        self.excel_radio = QRadioButton(
            "Excel File"
        )

        self.manual_radio.setChecked(
            True
        )
        
        self.manual_radio.toggled.connect(
            self.update_source_mode
        )

        self.excel_radio.toggled.connect(
            self.update_source_mode
        )

        source_group = QButtonGroup(self)

        source_group.addButton(
            self.manual_radio
        )

        source_group.addButton(
            self.excel_radio
        )

        layout.addWidget(
            self.manual_radio
        )

        layout.addWidget(
            self.excel_radio
        )
        
        # =====================
        # MANUAL KEYWORD
        # =====================

        self.keyword_widget = QWidget()

        keyword_layout = QVBoxLayout()

        keyword_layout.setContentsMargins(
            0, 0, 0, 0
        )

        keyword_layout.addWidget(
            QLabel("Keyword")
        )

        self.keyword_input = QLineEdit()

        self.keyword_input.setPlaceholderText(
            "Moonlit Beaches & Memories"
        )

        keyword_layout.addWidget(
            self.keyword_input
        )

        self.keyword_widget.setLayout(
            keyword_layout
        )

        layout.addWidget(
            self.keyword_widget
        )

        # =====================
        # EXCEL FILE
        # =====================

        self.excel_widget = QWidget()

        excel_layout = QVBoxLayout()

        excel_layout.setContentsMargins(
            0, 0, 0, 0
        )

        excel_layout.addWidget(
            QLabel("Excel File")
        )

        excel_row = QHBoxLayout()

        self.excel_input = QLineEdit()

        excel_btn = QPushButton(
            "Browse"
        )

        excel_btn.clicked.connect(
            self.browse_excel_file
        )

        excel_row.addWidget(
            self.excel_input
        )

        excel_row.addWidget(
            excel_btn
        )

        excel_layout.addLayout(
            excel_row
        )

        self.excel_widget.setLayout(
            excel_layout
        )

        layout.addWidget(
            self.excel_widget
        )

        # =====================
        # GENERATE
        # =====================

        layout.addWidget(
            QLabel("Generate")
        )

        self.seo_check = QCheckBox(
            "SEO"
        )

        self.thumb_check = QCheckBox(
            "Thumbnail"
        )

        self.seo_check.setChecked(
            True
        )

        self.thumb_check.setChecked(
            True
        )
        
        self.seo_check.stateChanged.connect(
            self.update_generate_card
        )

        self.thumb_check.stateChanged.connect(
            self.update_generate_card
        )

        layout.addWidget(
            self.seo_check
        )

        layout.addWidget(
            self.thumb_check
        )

        # =====================
        # SEO QUALITY
        # =====================

        layout.addWidget(
            QLabel("SEO Quality")
        )

        self.seo_quality = QComboBox()

        self.seo_quality.addItems([
            "Normal",
            "High",
            "Viral"
        ])

        self.seo_quality.setCurrentText(
            "High"
        )

        layout.addWidget(
            self.seo_quality
        )

        # =====================
        # THUMB STYLE
        # =====================

        layout.addWidget(
            QLabel("Thumbnail Style")
        )

        self.thumb_style = QComboBox()

        self.thumb_style.addItems([

            "Auto Detect",
            "Nature",
            "Cozy Cafe",
            "Luxury",
            "Rain",
            "Beach",
            "Tropical",
            "Forest",
            "Mountain",
            "Night Drive",
            "Space",
            "Fantasy",
            "Minimalist",
            "Dark Ambient",
            "LoFi Room",
            "Japanese Cafe"

        ])

        layout.addWidget(
            self.thumb_style
        )
        
        # =====================
        # OUTPUT
        # =====================

        layout.addWidget(
            QLabel("Output Folder")
        )

        output_row = QHBoxLayout()

        self.output_folder = QLineEdit()

        browse_btn = QPushButton(
            "Browse"
        )

        browse_btn.clicked.connect(
            self.browse_output
        )

        output_row.addWidget(
            self.output_folder
        )

        output_row.addWidget(
            browse_btn
        )

        layout.addLayout(
            output_row
        )

        layout.addWidget(
            QLabel("Output Name")
        )

        self.output_name = QLineEdit()

        layout.addWidget(
            self.output_name
        )

        # =====================
        # GENERATE BTN
        # =====================

        self.generate_btn = QPushButton(
            "GENERATE"
        )
        
        self.generate_btn.clicked.connect(
            self.generate_clicked
        )

        self.generate_btn.setMinimumHeight(
            50
        )

        layout.addWidget(
            self.generate_btn
        )

        layout.addStretch()

        self.content.setLayout(
            layout
        )

        self.update_source_mode()

    def browse_output(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Output Folder"
        )

        if folder:

            self.output_folder.setText(
                folder
            )
    
    def update_source_mode(self):

        if self.manual_radio.isChecked():

            self.keyword_widget.show()

            self.excel_widget.hide()

            self.source_card.setText(
                "📝 MANUAL"
            )

        else:

            self.keyword_widget.hide()

            self.excel_widget.show()

            self.source_card.setText(
                "📊 EXCEL"
            )

        self.update_generate_card()


    def browse_excel_file(self):

        file_name, _ = QFileDialog.getOpenFileName(

            self,

            "Select Excel File",

            "",

            "Excel Files (*.xlsx *.xls)"

        )

        if file_name:

            self.excel_input.setText(
                file_name
            )
    
    def update_generate_card(self):

        seo = self.seo_check.isChecked()

        thumb = self.thumb_check.isChecked()

        if seo and thumb:

            text = "SEO+THUMB"

        elif seo:

            text = "SEO ONLY"

        elif thumb:

            text = "THUMB ONLY"

        else:

            text = "NONE"

        self.generate_card.setText(
            f"GENERATE\n{text}"
        )
    
    def load_default_settings(self):

        try:

            settings = load_settings()

            self.output_folder.setText(

                settings.get(
                    "output_folder",
                    ""
                )

            )

        except:

            pass
            
    def generate_clicked(self):

        self.status_card.setText(
            "🟡 GENERATING"
        )
        
        try:

            self.main_window.stack.setCurrentWidget(
                self.main_window.log_page
            )

            self.main_window.log_page.add_log(
                "[AI STUDIO] Starting generation..."
            )

        except:

            pass

        try:

            import os

            keyword = self.keyword_input.text().strip()
            
            excel_file = self.excel_input.text().strip()

            quality = self.seo_quality.currentText()

            folder = self.output_folder.text().strip()

            name = self.output_name.text().strip()

            if not name:

                name = keyword.replace(
                    " ",
                    "_"
                )

            if not folder:

                raise Exception(
                    "Output Folder belum dipilih"
                )
                
            if self.excel_radio.isChecked():

                if not excel_file:

                    raise Exception(
                        "Excel File belum dipilih"
                    )

            os.makedirs(
                folder,
                exist_ok=True
            )

            saved_files = []
            
            keywords = []

            if self.excel_radio.isChecked():

                df = pd.read_excel(
                    excel_file
                )

                if "keyword" not in df.columns:

                    raise Exception(
                        "Kolom 'keyword' tidak ditemukan"
                    )

                keywords = df[
                    "keyword"
                ].dropna().tolist()

                if not keywords:

                    raise Exception(
                        "Keyword kosong"
                    )

            else:

                keywords = [
                    keyword
                ]

            self.worker = AIStudioWorker(

                keywords=keywords,

                folder=folder,

                quality=quality,

                make_seo=self.seo_check.isChecked(),

                make_thumb=self.thumb_check.isChecked()

            )

            self.worker.log.connect(
                self.main_window.log_page.add_log
            )

            self.worker.progress.connect(
                self.ai_progress
            )

            self.worker.finished.connect(
                self.ai_finished
            )

            self.worker.error.connect(
                self.ai_error
            )

            self.worker.start()

            return

        except Exception as e:

            self.status_card.setText(
                "🔴 ERROR"
            )

            from PySide6.QtWidgets import QMessageBox

            QMessageBox.critical(

                self,

                "Error",

                str(e)

            )


    def ai_finished(self, saved_files):

        self.status_card.setText(
            "🟢 DONE"
        )

        try:
            self.main_window.log_page.add_log(
                "[AI STUDIO] Completed successfully"
            )
        except:
            pass

        self.keyword_input.clear()
        self.output_name.clear()
        
    def ai_progress(self, value):

        try:

            self.main_window.log_page.progress.setValue(
                value
            )

        except Exception as e:

            print(
                "[AI STUDIO PROGRESS ERROR]",
                e
            )

    def ai_error(self, message):

        self.status_card.setText(
            "🔴 ERROR"
        )

        try:
            self.main_window.log_page.add_log(
                f"[AI STUDIO ERROR] {message}"
            )
        except:
            pass