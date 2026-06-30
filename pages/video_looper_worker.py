from PySide6.QtCore import (
    QThread,
    Signal
)

import os

from pages.video_looper_engine import (
    VideoLooperEngine
)


class VideoLooperWorker(QThread):

    log = Signal(str)

    progress = Signal(int)

    finished = Signal(bool)

    def __init__(
        self,
        video_folder,
        music_folder,
        output_folder,
        hours,
        minutes,
        smooth_loop,
        mute_audio,
        output_name
    ):

        super().__init__()

        self.video_folder = video_folder

        self.music_folder = music_folder

        self.output_folder = output_folder

        self.hours = hours

        self.minutes = minutes

        self.smooth_loop = smooth_loop

        self.mute_audio = mute_audio

        self.output_name = output_name

        self.is_running = True

        self.engine = VideoLooperEngine()

    def stop(self):

        self.is_running = False

    def run(self):

        try:

            self.log.emit(
                "[START] VIDEO LOOPER"
            )

            videos = []

            for file in os.listdir(
                self.video_folder
            ):

                if file.lower().endswith(
                    (
                        ".mp4",
                        ".mov",
                        ".mkv",
                        ".avi"
                    )
                ):

                    videos.append(

                        os.path.join(
                            self.video_folder,
                            file
                        )

                    )

            if len(videos) == 0:

                self.log.emit(
                    "[ERROR] NO VIDEO FILE FOUND"
                )

                self.finished.emit(
                    False
                )

                return

            self.log.emit(
                f"[VIDEOS] {len(videos)}"
            )
            
            audio_count = 0

            for file in os.listdir(
                self.music_folder
            ):

                if file.lower().endswith(
                    ".mp3"
                ):

                    audio_count += 1

            if audio_count == 0:

                self.log.emit(
                    "[ERROR] NO MP3 FILE FOUND"
                )

                self.finished.emit(
                    False
                )

                return

            audio_file = (
                self.engine.merge_audio_folder(

                    self.music_folder,

                    "cache/temp/merged_audio.mp3"
                )
            )

            audio_duration = (
                self.engine.get_duration(
                    audio_file
                )
            )

            self.log.emit(
                f"[AUDIO] {int(audio_duration)}s"
            )

            target_seconds = (
                self.engine.get_target_seconds(

                    self.hours,

                    self.minutes
                )
            )
            
            if not self.is_running:

                self.log.emit(
                    "[STOPPED]"
                )

                return

            total = len(videos)

            done = 0

            for video in videos:

                if not self.is_running:

                    self.log.emit(
                        "[STOPPED]"
                    )

                    return

                video_name = os.path.splitext(
                    os.path.basename(video)
                )[0]

                smooth_video = os.path.join(

                    "cache/temp",

                    f"{video_name}_smooth.mp4"
                )

                output_video = os.path.join(

                    "cache/temp",

                    f"{video_name}_loop.mp4"
                )

                source_video = video

                if self.smooth_loop:

                    self.log.emit(
                        "[SMOOTH LOOP]"
                    )

                    self.engine.create_smooth_loop(

                        video,

                        smooth_video
                    )

                    source_video = smooth_video

                self.engine.render_loop_video(

                    source_video,

                    output_video,

                    target_seconds
                )

                self.log.emit(
                    f"[VIDEO READY] {os.path.basename(video)}"
                )
                
                if self.output_name.strip():

                    filename = (
                        f"{self.output_name}_{video_name}.mp4"
                    )

                else:

                    filename = (
                        f"{video_name}.mp4"
                    )

                final_output = os.path.join(

                    self.output_folder,

                    filename
                )

                self.engine.combine_video_audio(

                    output_video,

                    audio_file,

                    final_output
                )

                self.log.emit(
                    f"[DONE] {os.path.basename(final_output)}"
                )
                
                done += 1

                percent = int(
                    (done / total) * 100
                )

                self.progress.emit(
                    percent
                )

            self.engine.cleanup_cache()

            self.log.emit(
                "[COMPLETE] ALL VIDEOS FINISHED"
            )

            self.finished.emit(
                True
            )

        except Exception as e:

            self.log.emit(
                str(e)
            )
            
            try:

                self.engine.cleanup_cache()

            except:

                pass

            self.finished.emit(
                False
            )