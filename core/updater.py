import shutil
import subprocess
import sys
import time
from pathlib import Path


def wait_for_unlock(target):

    while True:

        try:

            with open(target, "ab"):
                return

        except Exception:

            time.sleep(0.5)


def main():

    if len(sys.argv) != 3:

        return

    update_file = Path(
        sys.argv[1]
    )

    target = Path(
        sys.argv[2]
    )

    if not update_file.exists():

        return

    wait_for_unlock(target)

    backup = target.with_suffix(
        target.suffix + ".bak"
    )

    try:

        if backup.exists():

            backup.unlink()

        if target.exists():

            shutil.move(
                target,
                backup
            )

        shutil.move(
            update_file,
            target
        )

        if backup.exists():

            backup.unlink()

        subprocess.Popen(
            [str(target)]
        )

    except Exception:

        if backup.exists():

            shutil.move(
                backup,
                target
            )


if __name__ == "__main__":

    main()