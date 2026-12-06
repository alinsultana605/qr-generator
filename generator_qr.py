import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Generează un cod QR din text sau dintr-un link.")
    parser.add_argument(
        "--fisier",
        type=Path,
        metavar="CALE",
        help="Citește conținutul dintr-un fișier text UTF-8, inclusiv pe mai multe rânduri.",
    )
    args = parser.parse_args()

    try:
        if args.fisier is None:
            content = input("Introdu linkul sau textul pentru codul QR: ")
        else:
            content = args.fisier.read_text(encoding="utf-8")
    except EOFError:
        parser.exit(1, "Nu ai introdus niciun text.\n")
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Fișierul nu a putut fi citit ca text UTF-8: {error}\n")

    if not content:
        parser.exit(1, "Introdu un link sau un text.\n")

    try:
        import qrcode
        from qrcode.exceptions import DataOverflowError
    except ImportError:
        parser.exit(1, 'Instalează biblioteca cu: python -m pip install "qrcode[pil]"\n')

    try:
        qr_image = qrcode.make(content)
    except DataOverflowError:
        parser.exit(1, "Textul este prea lung pentru un singur cod QR.\n")

    folder = Path.cwd()
    destination = folder / "cod_qr.png"
    counter = 2
    while destination.exists():
        destination = folder / f"cod_qr_{counter}.png"
        counter += 1

    qr_image.save(destination)
    print(f"Codul QR a fost salvat în {destination}")


if __name__ == "__main__":
    main()
