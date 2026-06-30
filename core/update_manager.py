from pathlib import Path
import subprocess
import sys

from components.update_dialog import UpdateDialog
from core.update_worker import UpdateWorker


CACHE_DIR = Path("cache")
CACHE_DIR.mkdir(exist_ok=True)

UPDATE_FILE = CACHE_DIR / "update.tmp"


class UpdateManager:

    def __init__(
        self,
        download_url: str,
        parent=None
    ):

        self.download_url = download_url

        self.parent = parent

        self.dialog = UpdateDialog(parent)

        self.worker = UpdateWorker(
            download_url
        )

        self.worker.progress.connect(
            self.dialog.set_progress
        )

        self.worker.finished.connect(
            self.finished
        )

        self.worker.failed.connect(
            self.failed
        )

    # ==========================================
    # START
    # ==========================================

    def start(self):

        if not self.download_url:
            return

        self.dialog.set_progress(0)

        self.dialog.set_status(
            "Downloading update..."
        )

        self.dialog.show()

        self.worker.start()

    # ==========================================
    # FAILED
    # ==========================================

    def failed(
        self,
        message
    ):

        self.dialog.set_status(message)

    # ==========================================
    # FINISHED
    # ==========================================

    def finished(self):

        self.dialog.set_progress(100)

        self.dialog.set_status(
            "Installing update..."
        )

        self.install()

    # ==========================================
    # INSTALL
    # ==========================================

    def install(self):

        updater = Path("updater.exe")

        if not updater.exists():

            updater = Path(
                "core/updater.py"
            )

        if not updater.exists():

            self.dialog.set_status(
                "Updater not found."
            )

            return

        if updater.suffix == ".py":

            subprocess.Popen(

                [

                    sys.executable,

                    str(updater),

                    str(UPDATE_FILE),

                    sys.executable

                ]

            )

        else:

            subprocess.Popen(

                [

                    str(updater),

                    str(UPDATE_FILE),

                    sys.executable

                ]

            )

        self.dialog.close()

        raise SystemExit