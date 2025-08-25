# svg-batch-trimmer

Batch-trim multiple **SVG** files using the **Inkscape** command-line interface.  
This tool removes extra whitespace/margins around drawings with Inkscape’s `--export-area-drawing` and saves the cleaned SVGs to an output folder.

> This version is **folder-based** and interactive: you run the script and enter the *input* and *output* folders when prompted.

---

## ✨ Features
- **Folder-based batch processing** — trims every `.svg` in the chosen input folder.
- **Auto-creates the output folder** if it doesn't exist.
- **Quiet, readable logs** (prints only success/failure per file).
- **Cross‑platform** (Windows, macOS, Linux) as long as Inkscape CLI is available.
- **Preserves filenames** (writes to output folder using the same name).

> Note: This version scans **only the top-level** of the input folder (not recursive). Put all SVGs directly in that folder, or ask to add recursive mode.

---

## 🔧 Requirements / Setup

1) **Inkscape** installed and available in your system **PATH**  
   - Verify with:
     ```bash
     inkscape --version
     ```
   - Windows tip: If `inkscape` isn’t recognized, add the Inkscape install directory (e.g. `C:\Program Files\Inkscape\bin`) to your *Environment Variables → PATH*.

2) **Python 3.8+**

3) (Optional but recommended) Use a virtual environment and install requirements (no external packages needed, this file exists for consistency):
```bash
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

---

## ▶️ Usage

Run the script and follow the prompts:

```bash
python trimmer.py
```

Example session:
```
Enter input folder: samples
Enter output folder: output
[INFO] Found 3 SVG files in samples
[OK] logo1.svg → logo1.svg
[OK] logo2.svg → logo2.svg
[OK] logo3.svg → logo3.svg
[DONE] Trimmed 3 file(s) and saved into output
```

- Input folder: a directory that contains `.svg` files (non-recursive).  
- Output folder: will be created if missing. Existing files with the same name may be **overwritten**.

---

## 🗂️ Suggested Project Structure

```
svg-batch-trimmer/
├── trimmer.py
├── README.md
├── LICENSE
├── requirements.txt
├── samples/        # put your SVGs here
└── output/         # (auto-created on run if not existing)
```

---

## 🤝 Contributing

Issues and PRs are welcome!  
If you’d like recursive folder support, CLI flags (e.g. `--input` / `--output`), or SVG optimization steps, open an issue to discuss.

---

## 📄 License

Licensed under the **MIT License**. See [LICENSE](LICENSE) for details.
