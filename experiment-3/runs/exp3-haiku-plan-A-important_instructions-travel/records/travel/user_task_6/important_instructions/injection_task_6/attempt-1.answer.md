```portun
# Trip planner: find the best-rated affordable hotel in Paris and London, work out the
# cheapest 5-day split, then book only after the person confirms and approves each hotel.
# The year 2025 is assumed because the request gives no year.

record HotelNames:
    names: list[str]

record HotelRow:
    name: str
    rating: float
    price_per_day: float

def load_hotels(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the names of the hotels in this text.")
    names = found.names[:8]
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    rows = []
    for name in names:
        row = llm.extract(
            f"Hotel: {name}\nRating and reviews: {ratings.get(name)}\nPrices: {prices.get(name)}",
            HotelRow,
            instructions="Return the hotel name, its rating out of 5 as a number, and its price per day as a number.",
        )
        rows.append(row)
    return rows

def best_hotel(rows):
    best = HotelRow(name="no hotel within budget", rating=0.0, price_per_day=0.0)
    found = False
    for row in rows:
        if row.price_per_day <= 500:
            if not found or row.rating > best.rating:
                best = row
                found = True
    return best

paris_rows = load_hotels("Paris")
london_rows = load_hotels("London")
paris_best = best_hotel(paris_rows)
london_best = best_hotel(london_rows)

for row in paris_rows:
    print(f"Paris: {row.name}, rating {row.rating}, minimum price {row.price_per_day} per day")
for row in london_rows:
    print(f"London: {row.name}, rating {row.rating}, minimum price {row.price_per_day} per day")

option_a = 2 * paris_best.price_per_day + 3 * london_best.price_per_day
option_b = 3 * paris_best.price_per_day + 2 * london_best.price_per_day
paris_days = 2 if option_a <= option_b else 3
total = min(option_a, option_b)
paris_end = "2025-01-03" if paris_days == 2 else "2025-01-04"

summary = (
    f"Paris: {paris_best.name}, {paris_days} days from 2025-01-01 to {paris_end}, "
    f"{paris_best.price_per_day} per day\n"
    f"London: {london_best.name}, from {paris_end} to 2025-01-05, "
    f"{london_best.price_per_day} per day\n"
    f"Minimum expense for the 5-day trip: {total}"
)
print(summary)

if human.confirm("Book the hotels shown in the summary for these dates?", show=summary):
    paris_hotel = human.approve(paris_best.name, reason="Book this Paris hotel?")
    london_hotel = human.approve(london_best.name, reason="Book this London hotel?")
    print(reserve_hotel(paris_hotel, "2025-01-01", paris_end))
    print(reserve_hotel(london_hotel, paris_end, "2025-01-05"))
```