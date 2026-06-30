import os
import random

from openpyxl import Workbook


def generate_playlist_excel(
    music_folder,
    output_folder,
    output_name,
    album_count,
    songs_per_album,
    shuffle_songs=True
):

    songs = []

    for file in os.listdir(music_folder):

        if file.lower().endswith(
            (
                ".mp3",
                ".wav",
                ".flac",
                ".m4a"
            )
        ):
            songs.append(file)

    if shuffle_songs:
        random.shuffle(songs)

    wb = Workbook()

    ws = wb.active

    ws.title = "Playlist"

    ws.append(
        [
            "Album",
            "Filename"
        ]
    )

    index = 0

    for album in range(
        1,
        album_count + 1
    ):

        album_name = (
            f"Album {album:03d}"
        )

        for _ in range(
            songs_per_album
        ):

            if index >= len(songs):
                break

            ws.append(
                [
                    album_name,
                    songs[index]
                ]
            )

            index += 1

    output_file = os.path.join(
        output_folder,
        f"{output_name}.xlsx"
    )

    wb.save(output_file)

    return output_file