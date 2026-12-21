from abc import ABC, abstractmethod

class Media(ABC):
    def __init__(self, title: str,  year: int, rating: float, actors: list | None = None):
        self.title = title
        self.year = year
        self.rating = rating
        self.actors = actors if actors is not None else []

    @abstractmethod
    def get_total_duration_min(self) -> int:
        pass

    def get_cast_summary(self) -> str:
        if not self.actors:
            return "No cast listed"
        return ", ".join(actor.full_name() for actor in self.actors)


    def __str__(self) -> str:
        return f"{self.title} ({self.year}) - Rating: {self.rating}"