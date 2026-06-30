import os


class Generator:

    def __init__(self):
        pass

    def validate_folder(self, path):

        return os.path.exists(path)

    def get_mp3_files(self, folder):

        files = []

        for f in os.listdir(folder):

            if f.lower().endswith(".mp3"):
                files.append(
                    os.path.join(folder, f)
                )

        return files

    def get_images(self, folder):

        files = []

        for f in os.listdir(folder):

            if f.lower().endswith(
                (".jpg", ".jpeg", ".png")
            ):
                files.append(
                    os.path.join(folder, f)
                )

        return files