import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QStackedWidget,
)

# ==========================
# PAGES
# ==========================

from pages.dashboard_page import DashboardPage
from pages.manual_page import ManualPage
from pages.auto_page import AutoPage
from pages.log_page import LogPage
from pages.settings_page import SettingsPage
from pages.video_looper_page import VideoLooperPage
from pages.ai_studio_page import AIStudioPage

# ==========================
# CORE
# ==========================

from core.api import (
    activate,
    deactivate,
)

from core.hwid import get_hwid

from update import check_update
from update_dialog import show_update

update = check_update()

if update:
    show_update(update)

from version import APP_VERSION

print(APP_VERSION)

from update import check_update

update = check_update()

if update:
    print("Update tersedia:", update["version"])

from core.license import (
    load_license,
    save_license,
    remove_license,
)

from core.worker import GeneratorWorker


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.worker = None

        self.init_window()
        self.init_pages()
        self.init_layout()

        self.connect_sidebar()
        self.connect_buttons()

        self.check_license()

    # ==========================================
    # WINDOW
    # ==========================================

    def init_window(self):

        self.setWindowTitle(
            "TubeFactory Pro"
        )

        self.resize(
            1450,
            900
        )

    # ==========================================
    # PAGES
    # ==========================================

    def init_pages(self):

        self.stack = QStackedWidget()

        self.dashboard_page = DashboardPage()

        self.manual_page = ManualPage()

        self.auto_page = AutoPage()

        self.log_page = LogPage()

        self.video_looper_page = VideoLooperPage()

        self.settings_page = SettingsPage()

        self.ai_studio_page = AIStudioPage()

        self.pages = [

            self.dashboard_page,

            self.manual_page,

            self.auto_page,

            self.log_page,

            self.video_looper_page,

            self.settings_page,

            self.ai_studio_page,

        ]

        for page in self.pages:

            self.stack.addWidget(page)

    # ==========================================
    # LAYOUT
    # ==========================================

    def init_layout(self):

        layout = QVBoxLayout(self)

        layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        layout.setSpacing(0)

        layout.addWidget(
            self.stack
        )

        self.stack.setCurrentWidget(
            self.dashboard_page
        )
        
    # ==========================================
    # SIDEBAR
    # ==========================================

    def connect_sidebar(self):

        pages = [
            self.dashboard_page,
            self.manual_page,
            self.auto_page,
            self.log_page,
            self.settings_page,
            self.video_looper_page,
            self.ai_studio_page,
        ]

        for page in pages:

            if hasattr(page, "sidebar"):

                page.sidebar.menu_clicked.connect(
                    self.navigate
                )

    # ==========================================
    # NAVIGATION
    # ==========================================

    def navigate(self, page):

        if page == "dashboard":

            self.stack.setCurrentWidget(
                self.dashboard_page
            )

            return

        if not self.require_license():
            return

        page_map = {

            "manual": self.manual_page,

            "auto": self.auto_page,

            "logs": self.log_page,

            "settings": self.settings_page,

            "looper": self.video_looper_page,

            "ai": self.ai_studio_page,

        }

        widget = page_map.get(page)

        if widget:

            self.stack.setCurrentWidget(widget)

    # ==========================================
    # BUTTON
    # ==========================================

    def connect_buttons(self):

        self.dashboard_page.activation.activate_btn.clicked.connect(
            self.activate_license
        )
        
        self.dashboard_page.license_manager.released.connect(
            self.release_device
        )

        if hasattr(self.manual_page, "generate_btn"):

            self.manual_page.generate_btn.clicked.connect(
                self.start_manual_generation
            )

        if hasattr(self.manual_page, "stop_btn"):

            self.manual_page.stop_btn.clicked.connect(
                self.stop_generation
            )

    # ==========================================
    # LICENSE
    # ==========================================

    def check_license(self):

        data = load_license()

        if not data:

            self.dashboard_page.show_activation()

            self.dashboard_page.set_license_status(False)

            return

        # ==========================================
        # HWID CHECK
        # ==========================================

        current_hwid = get_hwid()

        saved_hwid = data.get("hwid", "")

        if current_hwid != saved_hwid:

            remove_license()

            self.dashboard_page.show_activation()

            self.dashboard_page.set_license_status(

                False,

                "License file is not valid for this computer."

            )

            return

        # ==========================================
        # LOAD DASHBOARD
        # ==========================================

        self.dashboard_page.show_dashboard()

        self.dashboard_page.set_license_status(True)

        self.dashboard_page.load_dashboard(
            data["license_key"]
        )

    # ==========================================
    # ACTIVATE
    # ==========================================

    def activate_license(self):

        key = self.dashboard_page.activation.license_edit.text().strip()

        if not key:

            self.dashboard_page.activation.set_status(
                "License Key kosong."
            )

            return

        self.dashboard_page.activation.activating()

        result = activate(
            key,
            get_hwid(),
            "Windows PC",
            APP_VERSION
        )

        if not result.get("success"):

            self.dashboard_page.activation.reset()

            self.dashboard_page.activation.set_status(
                result.get(
                    "message",
                    "Activation Failed"
                )
            )

            return

        save_license(
            result["member"]["license_key"],
            get_hwid()
        )

        self.dashboard_page.activation.hide_overlay()
        self.dashboard_page.activation.reset()

        self.dashboard_page.show_dashboard()

        self.dashboard_page.set_license_status(True)

        self.dashboard_page.load_dashboard(
            result["member"]["license_key"]
        )
        
    # ==========================================
    # RELEASE DEVICE
    # ==========================================

    def release_device(self):

        result = deactivate(

            self.dashboard_page.license_manager.key_value.text(),

            get_hwid()

        )

        if not result.get("success"):

            self.dashboard_page.license_manager.show_message(

                result.get(
                    "message",
                    "Release failed."
                ),

                False

            )

            return

        remove_license()

        self.dashboard_page.license_manager.show_message(
            "✓ Device released."
        )

        self.dashboard_page.license_manager.hide()

        self.dashboard_page.reset_dashboard()

        self.stack.setCurrentWidget(
            self.dashboard_page
        )
        
        self.dashboard_page.license_manager.reset_release_button()

    # ==========================================
    # LICENSE GUARD
    # ==========================================

    def require_license(self):

        data = load_license()

        if not data:

            self.stack.setCurrentWidget(
                self.dashboard_page
            )

            self.dashboard_page.show_activation()

            return False

        if data.get("hwid") != get_hwid():

            remove_license()

            self.stack.setCurrentWidget(
                self.dashboard_page
            )

            self.dashboard_page.show_activation()

            self.dashboard_page.set_license_status(

                False,

                "License belongs to another device."

            )

            return False

        return True
    # ==========================================
    # WORKER
    # ==========================================

    def connect_worker(self):

        if self.worker is None:
            return

        self.worker.progress.connect(
            self.update_progress
        )

        self.worker.log.connect(
            self.add_log
        )

        self.worker.finished.connect(
            self.generation_finished
        )

        if hasattr(self.worker, "stats"):

            self.worker.stats.connect(
                self.update_stats
            )

    # ==========================================
    # START GENERATOR
    # ==========================================

    def start_manual_generation(self):

        if not self.require_license():
            return

        if not self.manual_page.validate_fields():
            return

        self.worker = GeneratorWorker(

            music_folder=self.manual_page.music_edit.text(),

            thumb_folder=self.manual_page.thumb_edit.text(),

            output_folder=self.manual_page.output_edit.text(),

            excel_file=self.manual_page.excel_edit.text(),

            album_count=999999,

            show_spectrum=self.manual_page.spectrum_checkbox.isChecked(),

            show_particle=self.manual_page.particle_checkbox.isChecked(),

            show_lyrics=self.manual_page.lyrics_checkbox.isChecked(),

            generate_seo=self.manual_page.seo_checkbox.isChecked(),

            generate_ai_thumbnail=self.manual_page.ai_thumb_checkbox.isChecked()

        )

        self.connect_worker()

        self.manual_page.generate_btn.setEnabled(False)

        self.manual_page.stop_btn.setEnabled(True)

        self.log_page.log_text.clear()

        self.stack.setCurrentWidget(
            self.log_page
        )

        self.worker.start()

    # ==========================================
    # STOP
    # ==========================================

    def stop_generation(self):

        if self.worker is None:
            return

        try:

            self.worker.stop()

        except Exception as e:

            self.add_log(
                f"[ERROR] {e}"
            )
            
    # ==========================================
    # LOG
    # ==========================================

    def add_log(self, text):

        if hasattr(self.log_page, "add_log"):

            self.log_page.add_log(text)

        elif hasattr(self.log_page, "log_text"):

            self.log_page.log_text.appendPlainText(str(text))

    # ==========================================
    # PROGRESS
    # ==========================================

    def update_progress(self, value):

        if hasattr(self.log_page, "progress"):

            self.log_page.progress.setValue(value)

    # ==========================================
    # STATS
    # ==========================================

    def update_stats(
        self,
        total,
        finished,
        remaining
    ):

        if hasattr(self.log_page, "total_album"):

            self.log_page.total_album.setText(
                f"Total Album : {total}"
            )

        if hasattr(self.log_page, "finished_album"):

            self.log_page.finished_album.setText(
                f"Selesai : {finished}"
            )

        if hasattr(self.log_page, "remaining_album"):

            self.log_page.remaining_album.setText(
                f"Sisa : {remaining}"
            )

    # ==========================================
    # FINISHED
    # ==========================================

    def generation_finished(self):

        if hasattr(self.manual_page, "generate_btn"):

            self.manual_page.generate_btn.setEnabled(True)

        if hasattr(self.manual_page, "stop_btn"):

            self.manual_page.stop_btn.setEnabled(False)

        if hasattr(self.log_page, "progress"):

            self.log_page.progress.setValue(100)

        self.add_log("")
        self.add_log("==============================")
        self.add_log("Generation Finished")
        self.add_log("==============================")

        if hasattr(self.manual_page, "reset_form"):

            self.manual_page.reset_form()
            
# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    app.setStyleSheet("""
    QWidget{
        background:#101010;
        color:white;
        font-family:Segoe UI;
        font-size:12px;
    }

    QPushButton{
        background:#d4af37;
        color:black;
        border:none;
        border-radius:8px;
        padding:10px;
        font-weight:bold;
    }

    QPushButton:hover{
        background:#e5c14a;
    }

    QLineEdit,
    QTextEdit,
    QPlainTextEdit,
    QComboBox,
    QSpinBox{
        background:#1b1b1b;
        color:white;
        border:1px solid #333;
        border-radius:8px;
        padding:6px;
    }

    QProgressBar{
        background:#1b1b1b;
        border:1px solid #333;
        border-radius:8px;
        text-align:center;
    }

    QProgressBar::chunk{
        background:#d4af37;
    }
    """)

    window = MainWindow()

    window.show()

    sys.exit(app.exec())