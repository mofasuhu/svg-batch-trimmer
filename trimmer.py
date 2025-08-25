import os
import subprocess
import shutil

def check_inkscape():
    """Ensure Inkscape is installed and in PATH."""
    if shutil.which("inkscape") is None:
        print("[ERROR] Inkscape not found in PATH!")
        print("➡ Please install Inkscape and add it to your system PATH.")
        print("Download: https://inkscape.org/release/")
        exit(1)

def trim_svg(input_file, output_file):
    """Run Inkscape command to trim an SVG file."""
    try:
        subprocess.run(
            [
                "inkscape",
                input_file,
                "--export-area-drawing",
                "--export-type=svg",
                f"--export-filename={output_file}"
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        print(f"[OK] {os.path.basename(input_file)} → {os.path.basename(output_file)}")
    except subprocess.CalledProcessError as e:
        print(f"[FAIL] {input_file}: {e}")

def main():
    check_inkscape()

    input_dir = input("Enter input folder: ").strip()
    output_dir = input("Enter output folder: ").strip()

    if not os.path.isdir(input_dir):
        print(f"[ERROR] Input folder not found: {input_dir}")
        return

    os.makedirs(output_dir, exist_ok=True)

    svg_files = [f for f in os.listdir(input_dir) if f.lower().endswith(".svg")]
    if not svg_files:
        print("[INFO] No SVG files found in input folder.")
        return

    print(f"[INFO] Found {len(svg_files)} SVG files in {input_dir}")

    for svg in svg_files:
        input_path = os.path.join(input_dir, svg)
        output_path = os.path.join(output_dir, svg)
        trim_svg(input_path, output_path)

    print(f"[DONE] Trimmed {len(svg_files)} file(s) and saved into {output_dir}")

if __name__ == "__main__":
    main()
