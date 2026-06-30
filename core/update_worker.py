from pathlib import Path

import requests

from PySide6.QtCore import (
    QThread,
    Signal,
)

CACHE_DIR = Path("cache")
CACHE_DIR.mkdir(exist_ok=True)

UPDATE_FILE = CACHE_DIR / "update.tmp"

CHUNK_SIZE = 1024 * 128

TIMEOUT = 60


class UpdateWorker(QThread):

    progress = Signal(int)

    finished = Signal()

    failed = Signal(str)

    def __init__(self, download_url):

        super().__init__()

        self.download_url = download_url

    # ==========================================
    # RUN
    # ==========================================

    def run(self):

        try:

            response = requests.get(

                self.download_url,

                stream=True,

                timeout=TIMEOUT

            )

            response.raise_for_status()

            total = int(

                response.headers.get(

                    "Content-Length",

                    0

                )

            )

            downloaded = 0

            with open(
                UPDATE_FILE,
                "wb"
            ) as file:

                for chunk in response.iter_content(
                    CHUNK_SIZE
                ):

                    if not chunk:
                        continue

                    file.write(chunk)

                    downloaded += len(chunk)

                    if total > 0:

                        percent = int(

                            downloaded * 100 / total

                        )

                        self.progress.emit(
                            percent
                        )

            self.finished.emit()

        except Exception as e:

            self.failed.emit(
                str(e)
            )