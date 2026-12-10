from dataclasses import dataclass
from PIL import Image

@dataclass
class DocumentPage:
    page_number: int
    image: Image.Image
    width: int
    height: int

@dataclass
class Document:
    file_name: str
    page_count: int
    metadata: dict
    pages: list[DocumentPage]

    def get_page(self, page_number: int) -> DocumentPage:
        if not 1 <= page_number <= self.page_count:
            raise IndexError(f'Page number must be between 1 and {self.page_count}')

        return self.pages[page_number - 1]
