
import fitz
import pytest
from doclab.ingestions.pdf import load_pdf


@pytest.fixture
def sample_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    with fitz.open() as pdf:
        pdf.new_page()
        pdf.new_page()
        pdf.save(pdf_path)

    return pdf_path


def test_load_pdf_returns_document(sample_pdf):
    document = load_pdf(sample_pdf)

    assert document.file_name == "sample.pdf"
    assert document.page_count == 2
    assert len(document.pages) == 2


def test_page_numbers_are_one_indexed(sample_pdf):
    document = load_pdf(sample_pdf)

    assert document.pages[0].page_number == 1
    assert document.pages[1].page_number == 2


def test_get_page_returns_correct_page(sample_pdf):
    document = load_pdf(sample_pdf)

    page = document.get_page(2)

    assert page.page_number == 2


def test_invalid_page_raises_error(sample_pdf):
    document = load_pdf(sample_pdf)

    with pytest.raises(IndexError):
        document.get_page(3)


def test_missing_file_raises_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_pdf(tmp_path / "missing.pdf")


def test_invalid_dpi_raises_error(sample_pdf):
    with pytest.raises(ValueError):
        load_pdf(sample_pdf, dpi=0)
