from models import Movie, TvShow, Media

watchlist: list[Media] = [
    Movie("Inception", "Christopher Nolan", 2010, 148, 8.8),
    TvShow("Breaking Bad", "Vince Gilligan", 2008, 62, 47, 9.5),
    Movie("Parasite", "Bong Joon-ho", 2019, 132, 8.5),
    TvShow("Chernobyl", "Craig Mazin", 2019, 5, 65, 9.3),
]

total_minutes = 0

for item in watchlist:
    # Calls Movie.__str__() or TvShow.__str__()
    print(item)
    # Calls Movie.get_total_duration_min() or TvShow.get_total_duration_min()
    total_minutes += item.get_total_duration_min()

print("-" * 60)
print(f"Total watch time: {total_minutes} minutes")

