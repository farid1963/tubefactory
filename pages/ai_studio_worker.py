from PySide6.QtCore import (
    QThread,
    Signal
)

import os

from pages.ai_engine import (
    generate_seo,
    generate_thumbnail_title_ai,
    generate_thumbnail_image,
    add_thumbnail_text
)


class AIStudioWorker(QThread):

    log = Signal(str)
    progress = Signal(int)
    finished = Signal(list)
    error = Signal(str)

    def __init__(
        self,
        keywords,
        folder,
        quality,
        make_seo,
        make_thumb
    ):
        super().__init__()

        self.keywords = keywords
        self.folder = folder
        self.quality = quality

        self.make_seo = make_seo
        self.make_thumb = make_thumb

    def run(self):

        try:

            saved_files = []

            total = len(
                self.keywords
            )

            for index, keyword in enumerate(
                self.keywords,
                start=1
            ):

                self.log.emit(
                    f"[AI STUDIO] Processing {index}/{total} : {keyword}"
                )

                progress_value = int(
                    ((index - 1) / total) * 100
                )

                self.progress.emit(
                    progress_value
                )

                current_name = str(
                    index
                )

                # SEO

                if self.make_seo:

                    result = generate_seo(
                        keyword,
                        self.quality
                    )

                    seo_file = os.path.join(
                        self.folder,
                        f"{current_name}.txt"
                    )

                    with open(
                        seo_file,
                        "w",
                        encoding="utf-8"
                    ) as f:

                        f.write(
                            result
                        )

                    saved_files.append(
                        seo_file
                    )

                # THUMBNAIL

                if self.make_thumb:

                    thumb_file = os.path.join(
                        self.folder,
                        f"{current_name}.png"
                    )

                    generate_thumbnail_image(
                        keyword,
                        thumb_file
                    )

                    thumb_title = generate_thumbnail_title_ai(
                        keyword
                    )

                    add_thumbnail_text(
                        thumb_file,
                        thumb_title
                    )

                    saved_files.append(
                        thumb_file
                    )

                progress_value = int(
                    (index / total) * 100
                )

                self.progress.emit(
                    progress_value
                )

            self.progress.emit(
                100
            )

            self.finished.emit(
                saved_files
            )

        except Exception as e:

            self.error.emit(
                str(e)
            )