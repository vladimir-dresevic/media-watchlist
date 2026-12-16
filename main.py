from models import Movie, TvShow, Media


def print_watchlist_summary(watchlist: list[Media]) -> None:
    """Print each media item and total formatted watch time using polymorphism."""
    total_minutes = 0

    for item in watchlist:
        # Calls Movie.__str__ or TvShow.__str__ dynamically at runtime
        print(item)
        # Calls Movie.get_total_duration_min or TvShow.get_total_duration_min dynamically
        total_minutes += item.get_total_duration_min()

    print("-" * 60)
    print(f"Total watch time: {Media.format_duration(total_minutes)}")




watchlist: list[Media] = [
    Movie("Inception", "Christopher Nolan", 2010, 148, 8.8),
    TvShow("Breaking Bad", "Vince Gilligan", 2008, 62, 47, 9.5),
    Movie("Parasite", "Bong Joon-ho", 2019, 132, 8.5),
    TvShow("Chernobyl", "Craig Mazin", 2019, 5, 65, 9.3),
]

print_watchlist_summary(watchlist)
