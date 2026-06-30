# GUI V2.1 - Pabrik Lagu by Lumintu Family
import os
import random
import threading
import subprocess
import pandas as pd
import customtkinter as ctk
from tkinter import messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_FILE = os.path.join(BASE_DIR, "albums.xlsx")
MUSIC_DIR = os.path.join(BASE_DIR, "music")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
FFMPEG = os.path.join(BASE_DIR, "ffmpeg.exe")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Pabrik Lagu by Lumintu Family")
        self.geometry("1000x700")
        self.df = None

        ctk.CTkLabel(
            self,
            text="PABRIK LAGU BY LUMINTU FAMILY",
            font=("Arial", 24, "bold")
        ).pack(pady=10)

        ctk.CTkButton(
            self,
            text="LOAD EXCEL",
            command=self.load_excel
        ).pack(pady=5)

        self.progress = ctk.CTkProgressBar(self, width=700)
        self.progress.pack(pady=5)
        self.progress.set(0)

        self.info = ctk.CTkLabel(self, text="Belum ada data")
        self.info.pack()

        self.log = ctk.CTkTextbox(self, width=900, height=450)
        self.log.pack(pady=10)

        self.btn = ctk.CTkButton(
            self,
            text="GENERATE",
            state="disabled",
            command=self.start_generate
        )
        self.btn.pack()

    def write(self, msg):
        self.log.insert("end", msg + "\n")
        self.log.see("end")
        self.update()

    def load_excel(self):
        try:
            self.df = pd.read_excel(EXCEL_FILE)
            self.log.delete("1.0", "end")
            self.info.configure(text=f"Total Album : {len(self.df)}")

            for _, row in self.df.iterrows():
                self.write(f"[ALBUM] {row['AlbumTitle']}")

            self.btn.configure(state="normal")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def start_generate(self):
        threading.Thread(target=self.generate, daemon=True).start()

    def generate(self):

        os.makedirs(OUTPUT_DIR, exist_ok=True)

        all_mp3 = [
            f for f in os.listdir(MUSIC_DIR)
            if f.lower().endswith(".mp3")
        ]

        total = len(self.df)

        for idx, row in self.df.iterrows():

            album = str(row["AlbumTitle"]).strip()

            used = set()
            selected = []

            self.write(f"Generate: {album}")

            for col in self.df.columns:

                if not str(col).lower().startswith("song"):
                    continue

                value = row[col]

                if pd.isna(value):
                    continue

                song_name = str(value).strip()

                if song_name.lower() != "random":

                    target = song_name + ".mp3"

                    if target in all_mp3 and target not in used:

                        selected.append(
                            os.path.join(MUSIC_DIR, target)
                        )

                        used.add(target)
                        continue

                    self.write(
                        f"Warning: {song_name} tidak ditemukan -> random"
                    )

                candidates = [
                    x for x in all_mp3
                    if x not in used
                ]

                if candidates:

                    pick = random.choice(candidates)

                    selected.append(
                        os.path.join(MUSIC_DIR, pick)
                    )

                    used.add(pick)

            if not selected:
                self.write(f"SKIP: {album}")
                continue

            listfile = os.path.join(BASE_DIR, "list.txt")

            with open(listfile, "w", encoding="utf8") as f:

                for song in selected:
                    f.write(
                        f"file '{song.replace(chr(92),'/')}'\n"
                    )

            output_file = os.path.join(
                OUTPUT_DIR,
                album + ".mp3"
            )

            subprocess.run([
                FFMPEG,
                "-y",
                "-f", "concat",
                "-safe", "0",
                "-i", listfile,
                "-c", "copy",
                output_file
            ])

            self.progress.set((idx + 1) / total)

            self.write(
                f"Selesai: {album} ({len(selected)} lagu)"
            )

        self.write("SEMUA ALBUM SELESAI")

App().mainloop()
