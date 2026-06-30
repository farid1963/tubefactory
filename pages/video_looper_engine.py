import os
import math
import subprocess


class VideoLooperEngine:

    def __init__(self):

        pass

    def get_duration(
        self,
        file_path
    ):

        cmd = [

            "ffprobe",

            "-v",
            "error",

            "-show_entries",
            "format=duration",

            "-of",
            "default=noprint_wrappers=1:nokey=1",

            file_path
        ]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )

        return float(
            result.stdout.strip()
        )

    def calculate_loop_count(

        self,

        video_path,

        hours,

        minutes

    ):

        target_seconds = (

            hours * 3600

        ) + (

            minutes * 60

        )

        video_duration = self.get_duration(
            video_path
        )

        return math.ceil(

            target_seconds /

            video_duration

        )

    def get_target_seconds(

        self,

        hours,

        minutes

    ):

        return (

            hours * 3600

        ) + (

            minutes * 60

        )

    def merge_audio_folder(

        self,

        music_folder,

        output_audio

    ):

        audio_files = []

        for file in os.listdir(
            music_folder
        ):

            if file.lower().endswith(
                ".mp3"
            ):

                audio_files.append(

                    os.path.join(
                        music_folder,
                        file
                    )

                )

        audio_files.sort()

        list_file = (
            "cache/temp/audio_list.txt"
        )

        os.makedirs(
            "cache/temp",
            exist_ok=True
        )

        with open(
            list_file,
            "w",
            encoding="utf-8"
        ) as f:

            for audio in audio_files:

                f.write(
                    f"file '{audio}'\n"
                )

        cmd = [

            "ffmpeg",

            "-y",

            "-f",
            "concat",

            "-safe",
            "0",

            "-i",
            list_file,

            "-af",

            "afade=t=in:st=0:d=3,afade=t=out:d=5",

            "-c:a",
            "mp3",

            output_audio
        ]

        subprocess.run(
            cmd
        )

        return output_audio
        
    def render_loop_video(

        self,

        video_path,

        output_path,

        target_seconds

    ):

        video_duration = (
            self.get_duration(
                video_path
            )
        )

        loop_count = max(

            1,

            math.ceil(
                target_seconds /
                video_duration
            )

        )

        subprocess.run(

            [

                "ffmpeg",

                "-y",

                "-stream_loop",
                str(loop_count - 1),

                "-i",
                video_path,

                "-t",
                str(target_seconds),

                "-an",

                "-c:v",
                "libx264",

                "-preset",
                "ultrafast",

                output_path

            ]

        )

        return output_path
        
    def combine_video_audio(

        self,

        video_file,

        audio_file,

        output_file

    ):

        subprocess.run(

            [

                "ffmpeg",

                "-y",

                "-i",
                video_file,

                "-i",
                audio_file,

                "-c:v",
                "copy",

                "-c:a",
                "aac",

                "-shortest",

                output_file

            ]

        )

        return output_file
    
    def create_smooth_loop(

        self,

        input_video,

        output_video

    ):

        duration = self.get_duration(
            input_video
        )

        fade_duration = 1.0

        start_time = max(
            0,
            duration - fade_duration
        )

        filter_complex = (

            f"[0:v]split=2[v1][v2];"

            f"[v1]trim=0:{duration}[first];"

            f"[v2]trim={start_time}:{duration}[last];"

            f"[last][first]xfade="
            f"transition=fade:"
            f"duration={fade_duration}:"
            f"offset=0[outv]"
        )

        subprocess.run(

            [

                "ffmpeg",

                "-y",

                "-i",
                input_video,

                "-filter_complex",
                filter_complex,

                "-map",
                "[outv]",

                "-an",

                output_video

            ]

        )

        return output_video
        
    def cleanup_cache(self):

        cache_folder = (
            "cache/temp"
        )

        if not os.path.exists(
            cache_folder
        ):
            return

        for file in os.listdir(
            cache_folder
        ):

            full_path = os.path.join(
                cache_folder,
                file
            )

            try:

                if os.path.isfile(
                    full_path
                ):

                    os.remove(
                        full_path
                    )

            except:

                pass