from docx import Document
from pathlib import Path

# === Configuration ===
DOCX_PATH = "Installation.docx"         # Your existing docx file
SOURCE_DIR = "./your_software_folder"   # Folder containing code files

def append_code_to_docx(docx_path, source_dir):
    doc = Document(docx_path)
    base_path = Path(source_dir).resolve()

    for file_path in base_path.rglob("*"):
        if file_path.is_file() and not file_path.suffix in [".docx"]:  # Skip .docx and non-files
            rel_path = file_path.relative_to(base_path)
            try:
                content = file_path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                try:
                    content = file_path.read_text(encoding="latin1")
                except:
                    content = "<Unable to read file content>"

            # Header for the file
            doc.add_paragraph(f"\n=== File: {file_path.name} ===", style="Heading 2")
            doc.add_paragraph(f"Path: ./{rel_path}", style="Normal")

            # Add file content
            doc.add_paragraph(content, style="Normal")

    # Save changes
    doc.save(docx_path)
    print(f"Code appended successfully to {docx_path}")

# === Run Script ===
append_code_to_docx(DOCX_PATH, SOURCE_DIR)
