import subprocess
import random
import time
import os
import shutil

from faster_whisper import WhisperModel

class FFmpegEngine:
    
    def __init__(self):

        self.stop_requested = False

        self.total_duration = 0

    def load_lyrics(
        self,
        audio_file
    ):

        try:

            result = subprocess.run(

                [
                    "ffprobe",
                    "-v", "error",
                    "-show_entries",
                    "format_tags",
                    "-of", "default=noprint_wrappers=1",
                    audio_file
                ],

                capture_output=True,
                text=True,
                encoding="utf-8"
            )

            output = result.stdout

            start = output.find(
                "TAG:lyrics-eng="
            )

            if start == -1:

                start = output.find(
                    "TAG:lyrics="
                )

            if start == -1:

                return []

            lyrics_text = output[start:]

            if "TAG:encoder=" in lyrics_text:

                lyrics_text = lyrics_text.split(
                    "TAG:encoder=",
                    1
                )[0]

            lyrics_text = lyrics_text.replace(
                "TAG:lyrics-eng=",
                ""
            )

            lyrics_text = lyrics_text.replace(
                "TAG:lyrics=",
                ""
            )

            lines = []

            for line in lyrics_text.splitlines():

                line = line.strip()

                if line:

                    lines.append(
                        line
                    )

            return lines

        except Exception:

            return []


    def create_srt(
        self,
        lyrics_lines,
        duration
    ):
        
        os.makedirs(
            "cache/temp",
            exist_ok=True
        )

        srt_file = "cache/temp/temp_lyrics.srt"

        if not lyrics_lines:
            return None

        line_duration = duration / max(
            len(lyrics_lines),
            1
        )

        with open(
            srt_file,
            "w",
            encoding="utf-8"
        ) as f:

            for i, line in enumerate(
                lyrics_lines
            ):

                start = i * line_duration
                end = (i + 1) * line_duration

                def fmt(sec):

                    h = int(sec // 3600)
                    m = int((sec % 3600) // 60)
                    s = int(sec % 60)
                    ms = int(
                        (sec - int(sec))
                        * 1000
                    )

                    return (
                        f"{h:02}:{m:02}:{s:02},{ms:03}"
                    )

                f.write(
                    f"{i+1}\n"
                )

                f.write(
                    f"{fmt(start)} --> {fmt(end)}\n"
                )

                f.write(
                    f"{line}\n\n"
                )

        return srt_file
    
    def create_karaoke_ass(
        self,
        audio_file
    ):

        cache_dir = "cache/karaoke"

        os.makedirs(
            cache_dir,
            exist_ok=True
        )
        
        song_name = os.path.splitext(
            os.path.basename(audio_file)
        )[0]

        cache_file = os.path.join(
            cache_dir,
            f"{song_name}.ass"
        )

        if os.path.exists(cache_file):

            os.makedirs("cache/temp", exist_ok=True)

            target = "cache/temp/temp_lyrics.ass"

            shutil.copy(
                cache_file,
                target
            )

            print(f"[CACHE HIT] {song_name}")

            return target

        if not hasattr(
            self,
            "_whisper_model"
        ):

            self._whisper_model = WhisperModel(
                "tiny",
                device="cpu",
                compute_type="int8"
            )

        model = self._whisper_model

        segments, info = model.transcribe(
            audio_file,
            word_timestamps=True
        )
        
        os.makedirs(
            "cache/temp",
            exist_ok=True
        )

        ass_file = "cache/temp/temp_lyrics.ass"

        with open(
            ass_file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(
                """[Script Info]
    Title: Karaoke
    ScriptType: v4.00+

    [V4+ Styles]
    Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding

    Style: Karaoke,Montserrat SemiBold,30,&H00FFFFFF,&H0000FFD7,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,3,1,2,20,20,50,1

    [Events]
    Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
    """
            )

            def ass_time(sec):

                h = int(sec // 3600)
                m = int((sec % 3600) // 60)
                s = int(sec % 60)

                cs = int(
                    (sec - int(sec))
                    * 100
                )

                return (
                    f"{h}:{m:02}:{s:02}.{cs:02}"
                )

            for segment in segments:

                if not segment.words:
                    continue

                karaoke_text = ""

                for word in segment.words:

                    duration = int(
                        (word.end - word.start)
                        * 100
                    )

                    karaoke_text += (
                        f"{{\\k{duration}}}"
                        f"{word.word.strip()} "
                    )

                f.write(
                    f"Dialogue: 0,"
                    f"{ass_time(segment.start)},"
                    f"{ass_time(segment.end)},"
                    f"Karaoke,,0,0,0,,"
                    f"{karaoke_text}\n"
                )

        shutil.copy(
            ass_file,
            cache_file
        )

        print(
            f"[CACHE SAVE] {song_name}"
        )

        return ass_file
    
    def merge_audio(
        self,
        audio_files,
        output_audio
    ):

        try:

            os.makedirs(
                "cache/temp",
                exist_ok=True
            )

            list_file = "cache/temp/temp_merge.txt"

            with open(
                list_file,
                "w",
                encoding="utf-8"
            ) as f:

                for song in audio_files:

                    song = os.path.abspath(
                        song
                    )

                    f.write(
                        f"file '{song}'\n"
                    )

            command = [

                "ffmpeg",

                "-y",

                "-f", "concat",

                "-safe", "0",

                "-i", list_file,

                "-c:a", "libmp3lame",

                "-b:a", "192k",

                output_audio

            ]

            result = subprocess.run(
                command,
                capture_output=True,
                text=True
            )

            try:

                os.remove(
                    list_file
                )

            except:
                pass

            if result.returncode != 0:

                print(
                    "FFMPEG MERGE ERROR:"
                )

                print(
                    result.stderr
                )

                return False

            return os.path.exists(
                output_audio
            )

        except Exception as e:

            print(
                "MERGE ERROR =",
                str(e)
            )

            return False

    def create_video(
        self,
        audio_file,
        image_file,
        output_file,

        show_spectrum=True,
        show_particle=True,
        show_lyrics=False,

        log_callback=None,
        progress_callback=None
    ):

        scene_count = 5
        
        spectrum_folder = "assets/spectrums"
        particle_folder = "assets/particles"

        spectrum_files = [

            f for f in os.listdir(
                spectrum_folder
            )

            if f.endswith(".mp4")
        ]

        particle_files = [

            f for f in os.listdir(
                particle_folder
            )

            if f.endswith(".mp4")
        ]
        
        selected_spectrum = random.choice(
            spectrum_files
        )

        selected_particle = random.choice(
            particle_files
        )

        scene_data = []
        
        atmospheres = [

            "rain",

            "dust",

            "bokeh",

            "light_leak",

            "fog"
        ]
        
        for i in range(scene_count):

            atmosphere = random.choice(
               atmospheres
            )

            scene_text = (
               f"SCENE {i+1}: "
               f"{atmosphere}"
            )

            scene_data.append({

                "atmosphere": atmosphere,

                "size": random.choice([
                    220,
                    260,
                    320,
                    380,
                    450
                ]),

                "x": random.choice([
                    "20",
                    "W-w-20",
                    "(W-w)/2",
                    "W*0.25",
                    "W*0.75-w"
                ]),

                "y": random.choice([
                    "20",
                    "H-h-20",
                    "(H-h)/2",
                    "H*0.25",
                    "H*0.75-h"
                ])

            })

            print(scene_text)

            if log_callback:
                log_callback(scene_text)
        
        particle_path = os.path.join(
            particle_folder,
            selected_particle
        )

        spectrum_path = os.path.join(
            spectrum_folder,
            selected_spectrum
        )
        
        try:

            probe = subprocess.run(

                [
                    "ffprobe",
                    "-v", "error",
                    "-show_entries",
                    "format=duration",
                    "-of",
                    "default=noprint_wrappers=1:nokey=1",
                    audio_file
                ],

                capture_output=True,
                text=True
            )

            self.total_duration = float(
                probe.stdout.strip()
            )
            
            scene_duration = self.total_duration / 5
            
            lyrics_lines = self.load_lyrics(
                audio_file
            )

            subtitle_file = None

            if show_lyrics:

                if log_callback:
                    log_callback(
                        "[WHISPER] Generating karaoke subtitles..."
                    )

                subtitle_file = self.create_karaoke_ass(
                    audio_file
                )

                if log_callback:
                    log_callback(
                        "[WHISPER] Done"
                    )

                    log_callback(
                        f"[SRT] {subtitle_file}"
                    )
            
            lyrics_text = ""

            if show_lyrics and len(lyrics_lines) > 0:

                lyrics_text = lyrics_lines[0]

                lyrics_text = lyrics_text.replace(
                    "'",
                    "\\'"
                )

            if log_callback:

                log_callback(
                    f"[LYRICS FOUND] {len(lyrics_lines)}"
                )

                if len(lyrics_lines) > 0:

                    for i, line in enumerate(
                        lyrics_lines[:10]
                    ):

                        log_callback(
                            f"[LYRIC {i+1}] {line}"
                        )

            if len(lyrics_lines) > 0:

                log_callback(
                    f"[LYRICS SAMPLE] {lyrics_lines[0]}"
                )
            
            scene_times = []
            
            sizes = [
                s["size"]
                for s in scene_data
            ]

            positions_x = [
                s["x"]
                for s in scene_data
            ]

            positions_y = [
                s["y"]
                for s in scene_data
            ]

            for i in range(5):

                start_time = i * scene_duration

                end_time = (i + 1) * scene_duration

                scene_times.append(

                    (
                        start_time,
                        end_time
                    )
                )
                
                if log_callback:

                    log_callback(
                        f"[TOTAL] {self.total_duration:.2f}s"
                    )

                    log_callback(
                        f"[SCENE] {scene_duration:.2f}s"
                    )

            print(
                "SCENE DURATION =",
                scene_duration
            )
            
            print(
                "TOTAL DURATION =",
                self.total_duration
            )

        except:

            self.total_duration = 0

            sizes = [320, 320, 320, 320, 320]

            positions_x = [
                "20",
                "W-w-20",
                "(W-w)/2",
                "20",
                "W-w-20"
            ]

            positions_y = [
                "20",
                "20",
                "(H-h)/2",
                "H-h-20",
                "H-h-20"
            ]

            os.makedirs(
                "cache/temp",
                exist_ok=True
            )

            os.makedirs(
                "cache/karaoke",
                exist_ok=True
            )
        
        if self.total_duration <= 0:

            probe = subprocess.run(
                [
                    "ffprobe",
                    "-v", "error",
                    "-show_entries", 
                    "format=duration",
                    "-of",
                    "default=noprint_wrappers=1:nokey=1",
                    audio_file
                ],
                capture_output=True,
                text=True
            )

            self.total_duration = float(
                probe.stdout.strip()
            )

        scene_duration = self.total_duration / 5
        
        subtitle_filter = ""

        if show_lyrics:
            subtitle_filter = f",ass='{subtitle_file}'"

        # ==========================
        # FILTER COMPLEX
        # ==========================

        if show_particle and show_spectrum:

            if show_lyrics and subtitle_file:

                filter_complex = f"""
                [0:v]scale=854:480:force_original_aspect_ratio=increase,crop=854:480[bg];
                [2:v]scale={sizes[0]}:{sizes[0]},colorkey=black:0.25:0.15[particle];
                [3:v]scale=854:480,colorkey=black:0.25:0.15[spectrum];

                [bg][particle]overlay=
                x='if(lt(t,{scene_duration}),{positions_x[0]},
                if(lt(t,{scene_duration*2}),{positions_x[1]},
                if(lt(t,{scene_duration*3}),{positions_x[2]},
                if(lt(t,{scene_duration*4}),{positions_x[3]},
                {positions_x[4]}))))':
                y='if(lt(t,{scene_duration}),{positions_y[0]},
                if(lt(t,{scene_duration*2}),{positions_y[1]},
                if(lt(t,{scene_duration*3}),{positions_y[2]},
                if(lt(t,{scene_duration*4}),{positions_y[3]},
                {positions_y[4]}))))[tmp];

                [tmp][spectrum]overlay=0:0[tmp2];
                [tmp2]ass='{subtitle_file}'[outv]
                """

            else:

                filter_complex = f"""
                [0:v]scale=854:480:force_original_aspect_ratio=increase,crop=854:480[bg];
                [2:v]scale={sizes[0]}:{sizes[0]},colorkey=black:0.25:0.15[particle];
                [3:v]scale=854:480,colorkey=black:0.25:0.15[spectrum];

                [bg][particle]overlay=
                x='if(lt(t,{scene_duration}),{positions_x[0]},
                if(lt(t,{scene_duration*2}),{positions_x[1]},
                if(lt(t,{scene_duration*3}),{positions_x[2]},
                if(lt(t,{scene_duration*4}),{positions_x[3]},
                {positions_x[4]}))))':
                y='if(lt(t,{scene_duration}),{positions_y[0]},
                if(lt(t,{scene_duration*2}),{positions_y[1]},
                if(lt(t,{scene_duration*3}),{positions_y[2]},
                if(lt(t,{scene_duration*4}),{positions_y[3]},
                {positions_y[4]}))))[tmp];

                [tmp][spectrum]overlay=0:0[outv]
                """

        elif show_particle:

            if show_lyrics and subtitle_file:

                filter_complex = f"""
                [0:v]scale=854:480:force_original_aspect_ratio=increase,crop=854:480[bg];
                [2:v]scale={sizes[0]}:{sizes[0]},colorkey=black:0.25:0.15[particle];

                [bg][particle]overlay=
                x='if(lt(t,{scene_duration}),20,
                if(lt(t,{scene_duration*2}),W-w-20,
                if(lt(t,{scene_duration*3}),(W-w)/2,
                if(lt(t,{scene_duration*4}),20,
                W-w-20))))':
                y='if(lt(t,{scene_duration}),20,
                if(lt(t,{scene_duration*2}),20,
                if(lt(t,{scene_duration*3}),(H-h)/2,
                if(lt(t,{scene_duration*4}),H-h-20,
                H-h-20))))'
                [tmp];

                [tmp]ass='{subtitle_file}'[outv]
                """

            else:

                filter_complex = f"""
                [0:v]scale=854:480:force_original_aspect_ratio=increase,crop=854:480[bg];
                [2:v]scale={sizes[0]}:{sizes[0]},colorkey=black:0.25:0.15[particle];

                [bg][particle]overlay=
                x='if(lt(t,{scene_duration}),20,
                if(lt(t,{scene_duration*2}),W-w-20,
                if(lt(t,{scene_duration*3}),(W-w)/2,
                if(lt(t,{scene_duration*4}),20,
                W-w-20))))':
                y='if(lt(t,{scene_duration}),20,
                if(lt(t,{scene_duration*2}),20,
                if(lt(t,{scene_duration*3}),(H-h)/2,
                if(lt(t,{scene_duration*4}),H-h-20,
                H-h-20))))'
                [outv]
                """

        elif show_spectrum:

            if show_lyrics and subtitle_file:

                filter_complex = f"""
                [0:v]scale=854:480:force_original_aspect_ratio=increase,crop=854:480[bg];
                [3:v]scale=854:480,colorkey=black:0.25:0.15[spectrum];

                [bg][spectrum]overlay=0:0[tmp];
                [tmp]ass='{subtitle_file}'[outv]
                """

            else:

                filter_complex = f"""
                [0:v]scale=854:480:force_original_aspect_ratio=increase,crop=854:480[bg];
                [3:v]scale=854:480,colorkey=black:0.25:0.15[spectrum];

                [bg][spectrum]overlay=0:0[outv]
                """

        else:

            if show_lyrics and subtitle_file:

                filter_complex = f"""
                [0:v]scale=854:480:force_original_aspect_ratio=increase,crop=854:480[tmp];
                [tmp]ass='{subtitle_file}'[outv]
                """

            else:

                filter_complex = """
                [0:v]scale=854:480:force_original_aspect_ratio=increase,crop=854:480[outv]
                """
            
        command = [

            "ffmpeg",

            "-y",

            "-loop", "1",

            "-i", image_file,

            "-i", audio_file,

            "-stream_loop", "-1",
            "-i", particle_path,

            "-stream_loop", "-1",
            "-i", spectrum_path,

            "-filter_complex",
            filter_complex,
                

            "-map", "[outv]",

            "-map", "1:a",

            "-c:v", "libx264",

            "-preset", "ultrafast",

            "-tune", "stillimage",

            "-crf", "28",

            "-pix_fmt", "yuv420p",

            "-c:a", "aac",

            "-b:a", "192k",

            "-shortest",

            output_file
        ]

        try:

            start_time = time.time()

            if log_callback:

                log_callback(
                    f"[SCENES] {scene_count}"
                )
            
            if log_callback:

                log_callback(
                    f"[SPECTRUM] {selected_spectrum}"
                )

            if log_callback:
                log_callback(
                    f"[PARTICLE] {selected_particle}"
                )

            if log_callback:
                log_callback("[START] Render Dimulai")

            self.stop_requested = False
         
            process = subprocess.Popen(
                command,
                stderr=subprocess.PIPE,
                stdout=subprocess.PIPE,
                universal_newlines=True
            )

            for line in process.stderr:

                if self.stop_requested:

                    try:
                        process.kill()
                    except:
                        pass

                    if log_callback:
                        log_callback(
                           "[STOP] FFmpeg dihentikan"
                        )

                    return False

                print(line.strip())
                
                if "time=" in line:

                    print(
                        "[PROGRESS]",
                        line.strip()
                    )
                    
                    if progress_callback:

                        current_seconds = 0

                        try:

                            time_text = (
                                line.split("time=")[1]
                                .split(" ")[0]
                            )

                            h, m, s = time_text.split(":")

                            current_seconds = (
                                int(h) * 3600
                                + int(m) * 60
                                + float(s)
                            )

                        except:
                            pass

                        if self.total_duration > 0:

                            percent = int(
                                (current_seconds / self.total_duration)
                                * 100
                            )

                        else:

                            percent = 0

                        percent = min(
                            percent,
                            100
                        )

                        progress_callback(percent)

                if log_callback:

                    log_callback(
                       line.strip()
                    )

            process.wait()

            try:
                process.stdout.close()
                process.stderr.close()
            except:
                pass
            end_time = time.time()

            render_time = int(
                end_time - start_time
            )

            minutes = render_time // 60
            seconds = render_time % 60

            if log_callback:
                log_callback(
                    f"[FINISH] Render Selesai ({minutes}m {seconds}s)"
                )
            return process.returncode == 0

        except Exception as e:

            print("ERROR:", e)

            return False
            