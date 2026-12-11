import os
import argparse
import fitz

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf_path = os.path.join(project_root, 'data/raw/UNIDO IDR26 Overview.pdf')
output_dir = os.path.join(project_root, 'data/processed/pages/unido_idr26')

def render_pages(pdf_path: str, output_dir: str, page_numbers: list[int], dpi: int = 144):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f'PDF not found: {pdf_path}')

    os.makedirs(output_dir, exist_ok=True)

    with fitz.open(pdf_path) as pdf:
        for page_number in page_numbers:
            if not 1 <= page_number <= len(pdf):
                raise ValueError(f'Invalid page number: {page_number}')

            page = pdf.load_page(page_number - 1)
            pixmap = page.get_pixmap(matrix=fitz.Matrix(dpi / 72, dpi / 72), alpha=False,)

            output_path = os.path.join(output_dir, f'page_{page_number:04d}.png')
            pixmap.save(output_path)
            print(f'Saved: {output_path}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()

    parser.add_argument('--pages', nargs='+', type=int, default=[5, 13, 17])
    parser.add_argument('--dpi', type=int, default=144)

    args = parser.parse_args()
    render_pages(pdf_path=pdf_path, output_dir=output_dir, page_numbers=args.pages, dpi=args.dpi)
