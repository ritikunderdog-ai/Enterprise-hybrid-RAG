import re
from pathlib import Path
import fitz  # PyMuPDF


class PDFParser:
    """Extracts and cleans text page-by-page from PDF documents."""

    def clean_text(self, text: str) -> str:
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        lines = [line.strip() for line in text.splitlines()]
        return "\n".join(lines).strip()

    def parse(self, file_path: str) -> list[dict]:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"PDF file not found: {file_path}")

        pages_data = []
        with fitz.open(path) as doc:
            for page_num, page in enumerate(doc, start=1):
                raw_text = page.get_text("text")
                cleaned_text = self.clean_text(raw_text)

                if not cleaned_text:
                    continue

                pages_data.append({
                    "source_file": path.name,
                    "page_number": page_num,
                    "text": cleaned_text,
                })

        return pages_data