# === Stage 14: Постраничный вывод ===
# Project: ExamPrep
from dataclasses import dataclass, field


@dataclass
class ThemePage:
    page: int
    page_size: int
    total_themes: int = 0
    total_pages: int = 0

    def __post_init__(self):
        if self.page < 1:
            self.page = 1
        if self.page_size < 1:
            self.page_size = 1
        self.total_pages = max(1, (self.total_themes + self.page_size - 1) // self.page_size)

    @property
    def has_prev(self):
        return self.page > 1

    @property
    def has_next(self):
        return self.page < self.total_pages

    def start_index(self):
        return (self.page - 1) * self.page_size

    def end_index(self):
        return min(self.start_index() + self.page_size, self.total_themes)
