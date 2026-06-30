from PySide6.QtCore import QThread, Signal

from core.dashboard_service import DashboardService


class DashboardWorker(QThread):

    loaded = Signal(dict)
    failed = Signal(str)

    def __init__(self, license_key):
        super().__init__()
        self.license_key = license_key

    def run(self):

        try:

            service = DashboardService(
                self.license_key
            )

            data = service.load()

            self.loaded.emit(data)

        except Exception as e:

            self.failed.emit(str(e))