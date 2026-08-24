from pathlib import Path

import fitz


class PDFParsingError(Exception):
    pass


def extract_text_from_pdf(file_path: str | Path) -> str:
    path = Path(file_path)

    if not path.exists():
        raise PDFParsingError(
            f"PDF file does not exist: {path}"
        )

    if path.suffix.lower() != ".pdf":
        raise PDFParsingError(
            "Only PDF files are supported."
        )

    try:
        document = fitz.open(path)
    except Exception as exc:
        raise PDFParsingError(
            "Unable to open the PDF file."
        ) from exc

    try:
        if document.page_count == 0:
            raise PDFParsingError(
                "The uploaded PDF contains no pages."
            )

        pages: list[str] = []

        for page_number in range(document.page_count):
            page = document.load_page(page_number)
            page_text = page.get_text("text")
            pages.append(page_text)

        extracted_text = "\n".join(pages)

        if not extracted_text.strip():
            raise PDFParsingError(
                "No readable text was found in the PDF."
            )

        return extracted_text

    finally:
        document.close()