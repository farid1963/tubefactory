import os
import random
import subprocess

# CONFIG
ALBUM_COUNT = 5
MIN_SONGS = 10
MAX_SONGS = 20

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MUSIC_DIR = os.path.join(BASE_DIR, "music")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)

songs = []

for file in os.listdir(MUSIC_DIR):
    if file.lower().endswith(".mp3"):
        songs.append(os.path.join(MUSIC_DIR, file))

if len(songs) == 0:
    print("Tidak ada file mp3!")
    input()
    quit()

for album_num in range(1, ALBUM_COUNT + 1):

    song_count = random.randint(
        MIN_SONGS,
        min(MAX_SONGS, len(songs))
    )

    selected = random.sample(
        songs,
        song_count
    )

    list_file = os.path.join(
        BASE_DIR,
        "list.txt"
    )

    with open(list_file, "w", encoding="utf8") as f:

        for song in selected:
            f.write(
                f"file '{song}'\n"
            )

    temp_file = os.path.join(
        BASE_DIR,
        "temp.mp3"
    )

    print(
        f"Membuat Album {album_num}..."
    )

    subprocess.run([
        "ffmpeg.exe",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        list_file,
        "-c",
        "copy",
        temp_file
    ])

    output_file = os.path.join(
        OUTPUT_DIR,
        f"Album_{album_num:03d}.mp3"
    )

    subprocess.run([
        "ffmpeg.exe",
        "-y",
        "-i",
        temp_file,
        "-af",
        "afade=t=in:ss=0:d=2",
        output_file
    ])

print("SELESAI!")
input()