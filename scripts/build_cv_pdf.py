"""Generate assets/pdf/ahmad_hassan_cv.pdf from _data/cv.json via headless Chrome."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from cv import ROOT, load_cv, render_cv_print_html


def find_browser():
    env_chrome = os.environ.get("CHROME")
    if env_chrome and Path(env_chrome).exists():
        return env_chrome
    for name in (
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
        "msedge",
    ):
        found = shutil.which(name)
        if found:
            return found
    mac_chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    if mac_chrome.exists():
        return str(mac_chrome)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "assets" / "pdf" / "ahmad_hassan_cv.pdf",
        help="Output PDF path (default: assets/pdf/ahmad_hassan_cv.pdf)",
    )
    args = parser.parse_args()

    browser = find_browser()
    if not browser:
        sys.exit(
            "Error: no Chrome/Chromium binary found. "
            "Install Chrome/Chromium or set CHROME=/path/to/browser."
        )

    out_path = args.out.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    html_content = render_cv_print_html(load_cv())

    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = Path(tmpdir) / "cv.html"
        html_path.write_text(html_content, encoding="utf-8")

        cmd = [
            browser,
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={out_path}",
        ]
        if sys.platform.startswith("linux"):
            cmd.extend(["--no-sandbox", "--disable-dev-shm-usage"])
        cmd.append(html_path.as_uri())

        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            sys.exit(
                f"Error: {browser} failed with code {result.returncode}\n"
                f"{result.stderr.strip()}"
            )

    if not out_path.exists() or not out_path.read_bytes().startswith(b"%PDF-"):
        sys.exit(f"Error: {out_path} was not created as a valid PDF.")

    size_kb = out_path.stat().st_size / 1024
    print(f"Generated {out_path} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
