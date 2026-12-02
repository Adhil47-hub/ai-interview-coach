import pymupdf

def extract_text_from_pdf(pdf_bytes):
    try:
        doc = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        text = ""

        for page in doc:
            text += page.get_text()

        doc.close()
        return text

    except Exception as e:
        raise ValueError("Unable to read this PDF file.") from e