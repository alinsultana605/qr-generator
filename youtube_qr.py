from pathlib import Path
from urllib.parse import urlsplit


YOUTUBE_HOSTS = {
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "music.youtube.com",
    "youtu.be",
}


def main():
    link = input("Introdu linkul videoclipului de pe YouTube: ").strip()
    if "://" not in link:
        link = "https://" + link

    try:
        url = urlsplit(link)
        valid = (
            url.scheme in {"http", "https"}
            and url.netloc.lower() in YOUTUBE_HOSTS
            and url.path.strip("/")
            and not any(char.isspace() for char in link)
        )
    except ValueError:
        valid = False

    if not valid:
        raise SystemExit("Introdu un link YouTube valid.")

    try:
        import qrcode
    except ImportError:
        raise SystemExit('Instalează biblioteca cu: python3 -m pip install "qrcode[pil]"') from None

    destination = Path.cwd() / "cod_qr.png"
    counter = 2
    while destination.exists():
        destination = Path.cwd() / f"cod_qr_{counter}.png"
        counter += 1

    qrcode.make(link).save(destination)
    print(f"Codul QR a fost salvat în {destination}")


if __name__ == "__main__":
    main()
