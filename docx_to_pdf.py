"""Convert a DOCX file to PDF using LibreOffice."""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

def find_soffice():
    executable = shutil.which("soffice") or shutil.which("libreoffice")
    if not executable and sys.platform == "win32":
        path = Path(os.environ.get("PROGRAMFILES", "C:/Program Files"))
        path = path / "LibreOffice/program/soffice.exe"
        if path.is_file():
            executable = str(path)
    if not executable:
        raise FileNotFoundError("LibreOffice was not found. Install it or add soffice to PATH.")
    return executable


def convert(source: Path, destination: Path) -> None:
    if source.suffix.lower() != ".docx" or not source.is_file():
        raise ValueError("Source must be an existing DOCX file.")
    if destination.exists():
        raise FileExistsError(f"Output already exists: {destination}")
    executable = find_soffice()
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        profile = (temp / "profile").as_uri()
        result = subprocess.run(
            [executable, f"-env:UserInstallation={profile}", "--headless",
             "--convert-to", "pdf", "--outdir", str(temp), str(source)],
            capture_output=True, text=True, errors="replace", timeout=120,
        )
        output = temp / f"{source.stem}.pdf"
        if result.returncode != 0 or not output.is_file() or output.stat().st_size == 0:
            detail = result.stderr.strip() or result.stdout.strip() or "No PDF was produced."
            raise RuntimeError(f"Conversion failed: {detail}")
        with output.open("rb") as src, destination.open("xb") as dst:
            shutil.copyfileobj(src, dst)


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert a DOCX file to PDF.")
    parser.add_argument("source", nargs="?", help="Path to a DOCX file")
    args = parser.parse_args()
    source_text = args.source or input("DOCX path: ").strip().strip('"')
    if not source_text:
        print("Error: no source file provided.", file=sys.stderr)
        return 1
    source = Path(source_text).expanduser().resolve()
    destination = source.with_suffix(".pdf")
    try:
        convert(source, destination)
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(f"Created {destination}")
    return 0

if __name__ == "__main__":
    sys.exit(main())

