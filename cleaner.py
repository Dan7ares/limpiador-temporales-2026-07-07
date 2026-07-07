"""Delete common junk/temp files from a folder and report freed space."""
import argparse
from pathlib import Path

JUNK_PATTERNS = ["*.tmp", "*.temp", "*.log", "*.cache", "Thumbs.db", "*.bak", ".DS_Store"]


def find_junk(folder: Path) -> list[Path]:
    """Collect all files matching junk patterns under the folder."""
    junk = []
    for pattern in JUNK_PATTERNS:
        junk.extend(folder.rglob(pattern))
    return [p for p in junk if p.is_file()]


def main() -> None:
    parser = argparse.ArgumentParser(description="Limpia archivos temporales.")
    parser.add_argument("folder", help="Carpeta a limpiar")
    parser.add_argument("--delete", action="store_true", help="Elimina de verdad")
    args = parser.parse_args()

    folder = Path(args.folder).expanduser().resolve()
    junk = find_junk(folder)
    freed = 0
    for path in junk:
        size = path.stat().st_size
        freed += size
        action = "eliminado" if args.delete else "encontrado"
        print(f"[{action}] {path} ({size / 1024:.1f} KB)")
        if args.delete:
            path.unlink()

    verb = "Liberado" if args.delete else "Se liberaria"
    print(f"\n{verb}: {freed / (1024 * 1024):.2f} MB en {len(junk)} archivos")


if __name__ == "__main__":
    main()
