# 🧾 PDF ➜ DOCX Converter

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![pdf2docx](https://img.shields.io/badge/Library-pdf2docx-orange.svg)](https://pypi.org/project/pdf2docx/)
[![PyMuPDF](https://img.shields.io/badge/Dependency-PyMuPDF-lightgrey.svg)](https://pypi.org/project/PyMuPDF/)

A lightweight Python script to **convert PDF files into Word (.docx) documents** using the `pdf2docx` library.  
It includes a small compatibility fix for certain versions of the `fitz` (PyMuPDF) library.

---

## ✨ Features

✅ Convert any `.pdf` file to `.docx` format  
✅ Automatically handles missing `fitz.Rect.get_area()` method  
✅ Uses safe and clean filenames for output  
✅ Simple and beginner-friendly script  

---

## 🧩 Requirements

Install dependencies using pip:

```bash
pip install pdf2docx PyMuPDF
````

---

## 🚀 Usage

1. **Place your PDF file** in the same folder as the script.

2. **Update the file names** inside the code (if needed):

   ```python
   old_doc = "Old doc.pdf"          # Input PDF
   new_doc = "New doc.docx"   # Output DOCX
   ```

3. **Run the script:**

   ```bash
   python convert_pdf_to_docx.py
   ```

4. 🎉 Your converted `.docx` file will appear in the same folder.

---

## ⚙️ Code Overview

```python
try:
    import fitz  # PyMuPDF
except Exception:
    fitz = None

# Add missing 'get_area' method for compatibility
if fitz is not None and not hasattr(fitz.Rect, "get_area"):
    def get_area(self):
        try:
            return self.width * self.height
        except Exception:
            return abs((self.x1 - self.x0) * (self.y1 - self.y0))
    fitz.Rect.get_area = get_area

from pdf2docx import Converter

old_doc = "Old doc.pdf"
new_doc = "New doc.docx"

obj = Converter(old_doc)
obj.convert(new_doc)
obj.close()
```

---

## 🧠 Example

| Input PDF        | Output DOCX             |
| ---------------- | ----------------------- |
| `Old doc.pdf` | `New doc.docx` |

---

## ⚠️ Notes

* Make sure your PDF is **not password-protected**.
* For large PDFs, conversion may take a few seconds.
* Avoid using spaces or special characters in file names.

---

## 🪪 License

This project is licensed under the [MIT License](LICENSE).
You can freely use, modify, and distribute it for personal or academic use.

---

## 💡 Author

**Muhammad Asif**
📧 *Developed for learning and practical use in automation & file conversion tasks.*

---

### ⭐ If you find this useful, give it a star on GitHub!


