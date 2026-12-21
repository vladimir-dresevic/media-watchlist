from .media import Media

class TvShow(Media):
    def __init__(self, title: str, creator: str, year: int, episodes: int, episode_duration_min: int, rating: float, actors: list | None = None):
        super().__init__(title, year, rating, actors)

        self.creator = creator
        self.episodes = episodes
        self.episode_duration_min = episode_duration_min

    def get_total_duration_min(self) -> int:
        return self.episodes * self.episode_duration_min

    def __str__(self) -> str:
        return f"[TV SHOW] {super().__str__()} | Creator: {self.creator} | Cast: {self.get_cast_summary()}"