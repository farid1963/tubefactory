import subprocess
import sys
import os

def install_and_restart(installer_path, app_path):

    subprocess.Popen(
        [
            installer_path,
            "/S"
        ]
    ).wait()

    subprocess.Popen(
        [app_path]
    )

    os._exit(0)