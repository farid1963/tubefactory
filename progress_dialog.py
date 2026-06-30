import customtkinter as ctk

class DownloadDialog(ctk.CTkToplevel):

    def __init__(self, master=None):
        super().__init__(master)

        self.title("Downloading Update")
        self.geometry("420x140")

        self.label = ctk.CTkLabel(
            self,
            text="Downloading..."
        )
        self.label.pack(pady=15)

        self.progress = ctk.CTkProgressBar(self)
        self.progress.pack(
            fill="x",
            padx=20
        )

        self.progress.set(0)

        self.percent = ctk.CTkLabel(
            self,
            text="0%"
        )
        self.percent.pack(pady=10)

    def update_progress(
        self,
        value
    ):
        self.progress.set(value)

        self.percent.configure(
            text=f"{int(value*100)}%"
        )

        self.update()