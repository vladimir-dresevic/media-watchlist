from .media import Media

class Movie(Media):
    def __init__(self, title: str, director: str, year: int, duration_min: int, rating: float, actors: list | None = None):
        super().__init__(title, year, rating, actors)

        self.director = director
        self.duration_min = duration_min

    def get_total_duration_min(self) -> int:
        return self.duration_min

    def __str__(self) -> str:
        return f"[MOVIE] {super().__str__()} | Dir: {self.director} | Cast: {self.get_cast_summary()}"