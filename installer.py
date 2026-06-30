import subprocess
import sys
import os

def install_update(installer_path):

    subprocess.Popen(
        [installer_path],
        shell=True
    )

    os._exit(0)