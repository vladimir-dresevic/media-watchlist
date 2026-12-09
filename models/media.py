from abc import ABC, abstractmethod

class Media(ABC):
    def __init__(self, title: str,  year: int, rating: float):
        self.title = title
        self.year = year
        self.rating = rating

    @abstractmethod
    def get_total_duration_min(self) -> int:
        pass

    def __str__(self) -> str:
        return f"{self.title} ({self.year}) - Rating: {self.rating}"