import io
from pathlib import Path
import fitz
from PIL import Image
from doclab.schemas.document import Document, DocumentPage


def load_pdf(file_path: str | Path,dpi: int = 144) -> Document:
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f'PDF not found: {file_path}')

    if file_path.suffix.lower() != '.pdf':
        raise ValueError('Input file must be a PDF')

    if dpi <= 0:
        raise ValueError('DPI must be positive')

    pages = []

    with fitz.open(file_path) as pdf:
        metadata = pdf.metadata or {}
        page_count = len(pdf)

        zoom = dpi / 72
        matrix = fitz.Matrix(zoom, zoom)

        for index in range(page_count):
            pdf_page = pdf.load_page(index)
            pixmap = pdf_page.get_pixmap(matrix=matrix,alpha=False,)
            image = Image.open(io.BytesIO(pixmap.tobytes('png'))).convert('RGB')

            document_page = DocumentPage(page_number=index + 1, image=image, width=image.width, height=image.height)
            pages.append(document_page)

    document = Document(
        file_name=file_path.name,
        page_count=page_count,
        metadata=metadata,
        pages=pages,
    )
    return document
