import customtkinter as ctk
import webbrowser

def show_update(data):

    win = ctk.CTkToplevel()

    win.title("Update Tersedia")

    win.geometry("400x250")

    ctk.CTkLabel(
        win,
        text=f"Versi {data['version']} tersedia",
        font=("Arial",18,"bold")
    ).pack(pady=15)

    ctk.CTkLabel(
        win,
        text=data["description"],
        wraplength=350
    ).pack(pady=10)

    ctk.CTkButton(
        win,
        text="Update Sekarang",
        command=lambda:webbrowser.open(data["download_url"])
    ).pack(pady=10)

    ctk.CTkButton(
        win,
        text="Nanti",
        command=win.destroy
    ).pack()