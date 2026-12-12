# === Stage 13: Постраничный вывод ===
# Project: SkinCareLog
from dataclasses import dataclass, field
from typing import Generic, Iterator, TypeVar


T = TypeVar("T")


@dataclass
class Paginator(Generic[T]):
    items: list[T]
    page: int = 1
    page_size: int = 10

    def __post_init__(self) -> None:
        if self.page_size <= 0:
            raise ValueError("page_size must be a positive integer")
        if self.page < 1:
            raise ValueError("page must be >= 1")
        self.items = list(self.items)

    @property
    def total_pages(self) -> int:
        if not self.items:
            return 0
        return (len(self.items) + self.page_size - 1) // self.page_size

    def page_size(self, size: int) -> "Paginator[T]":
        if size <= 0:
            raise ValueError("page_size must be a positive integer")
        self.page_size = size
        return self

    def current_page(self) -> list[T]:
        start = (self.page - 1) * self.page_size
        end = start + self.page_size
        return self.items[start:end]

    def __iter__(self) -> Iterator[T]:
        return iter(self.current_page())

    def __len__(self) -> int:
        return len(self.current_page())


def paginate(items: list[T], page: int = 1, page_size: int = 10) -> Paginator[T]:
    return Paginator[T](items, page=page, page_size=page_size)


if __name__ == "__main__":
    products = ["Cleanser", "Toner", "Serum", "Moisturizer", "Sunscreen"]
    for chunk in paginate(products, page=1, page_size=2):
        print(chunk)
