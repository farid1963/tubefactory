from PySide6.QtCore import (
    QThread,
    Signal
)

import os
import openpyxl
import time

from core.ffmpeg_engine import FFmpegEngine

from pages.ai_engine import (
    generate_thumbnail_image,
    generate_thumbnail_title_ai,
    add_thumbnail_text
)


class GeneratorWorker(QThread):

    progress = Signal(int)
    log = Signal(str)
    finished = Signal()

    stats = Signal(
        int,
        int,
        int
    )

    def __init__(
        self,
        music_folder="music",
        thumb_folder="thumbnails",
        output_folder="output",
        excel_file="",
        album_count=100,

        show_spectrum=True,
        show_particle=True,
        show_lyrics=False,

        generate_seo=True,
        generate_ai_thumbnail=False
    ):
        super().__init__()

        self.music_folder = music_folder
        self.thumb_folder = thumb_folder
        self.output_folder = output_folder

        self.excel_file = excel_file

        self.album_count = album_count

        self.show_spectrum = show_spectrum
        self.show_particle = show_particle
        self.show_lyrics = show_lyrics

        self.generate_seo = generate_seo
        
        self.generate_ai_thumbnail = generate_ai_thumbnail

        self.ffmpeg = FFmpegEngine()

        self.is_running = True

        self.was_stopped = False

    def stop(self):

        self.is_running = False
        
        self.was_stopped = True
        
        try:
            self.ffmpeg.stop_requested = True
        except:
            pass

        self.log.emit(
            "[STOP] Process dihentikan user"
        )

    def run(self):

        self.is_running = True
        
        start_time = time.time()

        # ==========================
        # VALIDASI FOLDER
        # ==========================

        if not os.path.exists(
            self.music_folder
        ):

            self.log.emit(
                "[ERROR] Folder music tidak ditemukan"
            )

            self.finished.emit()
            return

        if (
            not self.generate_ai_thumbnail
            and
            not os.path.exists(self.thumb_folder)
        ):

            self.log.emit(
                "[ERROR] Folder thumbnail tidak ditemukan"
            )

            self.finished.emit()
            return

        os.makedirs(
            self.output_folder,
            exist_ok=True
        )

        # ==========================
        # LOAD EXCEL
        # ==========================

        if not os.path.exists(
            self.excel_file
        ):

            self.log.emit(
                "[ERROR] Excel tidak ditemukan"
            )

            self.finished.emit()
            return

        workbook = openpyxl.load_workbook(
          self.excel_file
        )    

        sheet = workbook.active

        album_title = sheet.cell(
            row=1,
            column=2
        ).value

        album_columns = []

        for col in range(2, sheet.max_column + 1):

            album_name = sheet.cell(
                row=1,
                column=col
            ).value

            if album_name:
                album_columns.append(col)

        total = len(album_columns)

        # ==========================
        # LOAD THUMBNAILS
        # ==========================

        thumbs = []

        if not self.generate_ai_thumbnail:

            for file in os.listdir(
                self.thumb_folder
            ):

                if file.lower().endswith(
                    (
                        ".jpg",
                        ".jpeg",
                        ".png"
                    )
                ):
                    thumbs.append(file)

            if len(thumbs) == 0:

                self.log.emit(
                    "[ERROR] Tidak ada file Thumbnail"
                )

                self.finished.emit()
                return
                
        music_map = {}

        for file in os.listdir(self.music_folder):

            if file.lower().endswith(".mp3"):

                name = os.path.splitext(file)[0].lower()

                music_map[name] = os.path.join(
                    self.music_folder,
                    file
                )

        thumb_map = {}

        if not self.generate_ai_thumbnail:

            for file in os.listdir(self.thumb_folder):

                name = os.path.splitext(file)[0]

                thumb_map[name] = os.path.join(
                    self.thumb_folder,
                    file
                )

        # ==========================
        # GENERATE
        # ==========================

        for index, col in enumerate(
            album_columns[:self.album_count]
        ):

            if not self.is_running:

                self.log.emit(
                    "[STOPPED] Generate dibatalkan"
                )

                break

            try:

                album_title = sheet.cell(
                    row=1,
                    column=col
                ).value

                thumb_id = str(
                    sheet.cell(
                        row=2,
                        column=col
                    ).value
                )

                album_songs = []

                for row in range(
                    7,
                    sheet.max_row + 1
                ):

                    song_name = sheet.cell(
                        row=row,
                        column=col
                    ).value

                    if song_name:

                        album_songs.append(
                            str(song_name).strip()
                        )

                audio_files = []

                for song in album_songs:

                    song_key = song.lower()

                    if song_key in music_map:

                        audio_files.append(
                            music_map[song_key]
                        )

                    else:

                        self.log.emit(
                            f"[MISSING] {song}"
                        )

                self.log.emit(
                    f"[SONGS] {len(audio_files)} Tracks"
                )
                
                self.log.emit(
                    f"[ALBUM] {album_title}"
                )

                self.log.emit(
                    f"[TRACK COUNT] {len(audio_files)}"
                )

                if len(audio_files) == 0:

                    self.log.emit(
                        "[SKIP] Album tidak memiliki MP3"
                    )

                    continue

                # ==================
                # THUMB ENGINE
                # ==================

                safe_title = "".join(
                    c for c in str(album_title)
                    if c not in '\\/:*?"<>|'
                ).strip()

                if self.generate_ai_thumbnail:

                    ai_dir = os.path.join(
                        self.output_folder,
                        "ai_thumbnails"
                    )

                    os.makedirs(
                        ai_dir,
                        exist_ok=True
                    )

                    thumb_path = os.path.join(
                        ai_dir,
                        safe_title + ".png"
                    )

                    self.log.emit(
                        "[AI THUMB] Generating..."
                    )

                    generate_thumbnail_image(
                        album_title,
                        thumb_path
                    )

                    thumb_title = generate_thumbnail_title_ai(
                        album_title
                    )

                    add_thumbnail_text(
                        thumb_path,
                        thumb_title
                    )
                    
                    if not os.path.exists(thumb_path):

                        self.log.emit(
                            "[AI THUMB] Generate gagal"
                        )

                        continue

                    thumb_name = os.path.basename(
                        thumb_path
                    )

                else:

                    thumb_path = thumb_map.get(
                        thumb_id
                    )

                    if thumb_path:

                        thumb_name = os.path.basename(
                            thumb_path
                        )

                    else:

                        self.log.emit(
                            f"[THUMB NOT FOUND] {thumb_id}"
                        )

                        continue
                
                # ==================
                # OUTPUT
                # ==================

                output_name = safe_title + ".mp4"

                output_path = os.path.join(
                    self.output_folder,
                    output_name
                )

                # ==================
                # SKIP EXISTING
                # ==================

                if os.path.exists(output_path):

                    self.log.emit(
                        f"[SKIP] {output_name} sudah ada"
                    )

                    if self.generate_seo:

                        try:

                            seo_title = f"{album_title} | Relaxing Music"

                            seo_description = (
                                f"{album_title}\n\n"
                                f"Relaxing music collection for study, sleep, focus and meditation.\n\n"
                                f"#relaxingmusic #ambientmusic #sleepmusic "
                                f"#studymusic #focusmusic #meditationmusic "
                                f"#backgroundmusic #calmmusic #chillmusic "
                                f"#instrumentalmusic"
                            )

                            self.save_seo_to_excel(
                                self.excel_file,
                                col,
                                seo_title,
                                seo_description
                            )

                            self.log.emit(
                                "[SEO] Excel Updated"
                            )

                        except Exception as e:

                            self.log.emit(
                                f"[SEO ERROR] {str(e)}"
                            )

                    done = index + 1

                    remaining = total - done

                    self.stats.emit(
                        total,
                        done,
                        remaining
                    )

                    percent = int(
                        (done / total) * 100
                    )

                    self.progress.emit(
                        percent
                    )

                    continue

                # ==================
                # LOG
                # ==================

                self.log.emit(
                    f"[{index+1}/{total}] {album_title}"
                )

                self.log.emit(
                    f"[THUMB] {thumb_name}"
                )

                # ==================
                # TEST ALBUM PARSER
                # ==================

                safe_name = "".join(

                    c for c in str(album_title)

                    if c not in '\\/:*?"<>|'

                )

                temp_audio = os.path.join(

                    self.output_folder,

                    f"{safe_name}_temp.mp3"
                )

                self.log.emit(
                    "[ALBUM] Building Album Audio"
                )

                success = self.ffmpeg.merge_audio(
                    audio_files,
                    temp_audio
                )

                if not os.path.exists(
                    temp_audio
                ):

                    self.log.emit(
                        "[ERROR] Temp audio gagal dibuat"
                    )

                    success = False

                if success:

                    self.log.emit(
                       "[VIDEO] Rendering Album Video"
                    )

                    self.log.emit(f"[AUDIO] {temp_audio}")
                    self.log.emit(f"[THUMB] {thumb_path}")
                    self.log.emit(f"[OUTPUT] {output_path}")

                    self.log.emit("[VIDEO] FFmpeg Start")
                    self.log.emit(
                        f"[CHECK AUDIO] {os.path.exists(temp_audio)}"
                    )

                    self.log.emit(
                        f"[CHECK THUMB] {os.path.exists(thumb_path)}"
                    )

                    self.log.emit(
                        f"[CHECK OUTPUT] {output_path}"
                    )
                  

                    if not self.is_running:

                        self.log.emit(
                            "[STOPPED] Generate dibatalkan"
                        )

                        break

                    success = self.ffmpeg.create_video(
                        temp_audio,

                        thumb_path,

                        output_path,

                        show_spectrum=
                        self.show_spectrum,

                        show_particle=
                        self.show_particle,

                        show_lyrics=
                        self.show_lyrics,

                        log_callback=
                        self.log.emit,

                        progress_callback=
                        lambda p: self.progress.emit(
                            int(
                                (
                                    index + (p / 100)
                                ) / total * 100
                            )
                        )
                    )

                    self.log.emit(
                        f"[VIDEO RESULT] {success}"
                    )

                    if os.path.exists(
                        temp_audio
                    ):

                        os.remove(
                            temp_audio
                        )

                if success:

                    if self.generate_seo:

                        try:

                            seo_title = f"{album_title} | Relaxing Music"

                            seo_description = (
                                f"{album_title}\n\n"
                                f"SEO Title:\n"
                                f"{seo_title}\n\n"
                                f"SEO Description + Hashtags:\n"
                                f"Relaxing music collection for study, sleep, focus and meditation.\n\n"
                                f"#relaxingmusic #ambientmusic #sleepmusic "
                                f"#studymusic #focusmusic #meditationmusic "
                                f"#backgroundmusic #calmmusic #chillmusic "
                                f"#instrumentalmusic"
                            )

                            self.save_seo_to_excel(
                                self.excel_file,
                                col,
                                seo_title,
                                seo_description
                            )

                            self.log.emit(
                                "[SEO] Excel Updated"
                            )

                        except Exception as e:

                            self.log.emit(
                                f"[SEO ERROR] {str(e)}"
                            )

                    self.log.emit(
                        f"✓ Finished: {album_title}"
                    )

                else:

                    self.log.emit(
                        f"✗ Failed: {album_title}"
                    )

                # ==================
                # STATS
                # ==================

                done = index + 1

                remaining = (
                    total - done
                )

                self.stats.emit(
                    total,
                    done,
                    remaining
                )
                
                elapsed = time.time() - start_time

                avg_time = elapsed / done

                eta = int(
                    avg_time * remaining
                )

                self.log.emit(
                    f"[ETA] {eta//60}m {eta%60}s remaining"
                )

                # ==================
                # PROGRESS
                # ==================

                percent = int(
                    (
                        done / total
                    ) * 100
                )

                self.progress.emit(
                    percent
                )

            except Exception as e:

                self.log.emit(
                    f"[ERROR] {str(e)}"
                )

        # ==========================

        if self.was_stopped:

            self.log.emit(
                "[STOPPED] Generate dibatalkan"
            )

        else:

            self.log.emit(
                "[SUCCESS] Semua proses selesai"
            )

        self.finished.emit()

    def save_seo_to_excel(
        self,
        excel_file,
        column,
        seo_title,
        seo_description
    ):

        wb = openpyxl.load_workbook(
            excel_file
        )

        ws = wb.active

        ws.cell(
            row=3,
            column=column
        ).value = seo_title

        ws.cell(
            row=4,
            column=column
        ).value = seo_description

        ws.column_dimensions[
            openpyxl.utils.get_column_letter(column)
        ].width = 80
        
        wb.save(excel_file)

        try:
            wb.close()
        except:
            pass
        