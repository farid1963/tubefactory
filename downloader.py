import os
import requests

def download_file(url):

    os.makedirs("updates", exist_ok=True)

    filename = os.path.join(
        "updates",
        os.path.basename(url)
    )

    r = requests.get(url, stream=True)

    total = int(
        r.headers.get(
            "content-length",
            0
        )
    )

    downloaded = 0

    with open(filename, "wb") as f:

        for chunk in r.iter_content(1024 * 64):

            if chunk:

                f.write(chunk)

                downloaded += len(chunk)

                if total:
                    print(
                        f"{downloaded*100//total}%"
                    )

    return filename