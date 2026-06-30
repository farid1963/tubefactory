import requests

from PySide6.QtCore import (
    QThread,
    Signal,
)

from core.api import API_KEY


class FeedbackWorker(QThread):

    success = Signal(str)
    failed = Signal(str)

    def __init__(self, api_url, data):
        super().__init__()

        self.api_url = api_url
        self.data = data

    def run(self):

        try:

            response = requests.post(

                self.api_url,

                headers={
                    "x-api-key": API_KEY
                },

                json=self.data,

                timeout=15,

            )

            response.raise_for_status()

            result = response.json()

            if result.get("success"):

                self.success.emit(
                    result.get(
                        "message",
                        "Feedback submitted."
                    )
                )

            else:

                self.failed.emit(
                    result.get(
                        "message",
                        "Failed to submit feedback."
                    )
                )

        except requests.RequestException as e:

            self.failed.emit(str(e))

        except Exception as e:

            self.failed.emit(str(e))