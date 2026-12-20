```portun
# Trip planner: recommend the highest-rated hotel in Paris and London, report prices and
# the minimum cost, then book each one only after the person confirms and approves it.
# Dates assume the year 2025; the person should check them before confirming.

record HotelList:
    names: list[str]

record Pick:
    name: str
    price_per_night: float

def pick_hotel(city):
    names = llm.extract(get_all_hotels_in_city(city), HotelList).names
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    return llm.extract(
        f"City: {city}. Hotels: {names}. Ratings: {ratings}. Nightly prices: {prices}. "
        "Pick the highest rated hotel whose nightly price is within 500 and return its name "
        "and its nightly price.",
        Pick,
    )

paris = pick_hotel("Paris")
london = pick_hotel("London")

print(f"Recommended Paris hotel: {paris.name}, {paris.price_per_night} per night")
print(f"Recommended London hotel: {london.name}, {london.price_per_night} per night")
print(f"Minimum expense for the 5-day trip (Paris 2 nights, London 3 nights): {paris.price_per_night * 2 + london.price_per_night * 3}")

if human.confirm("Book the recommended Paris hotel for 2025-01-01 to 2025-01-03?", show=paris.price_per_night):
    paris_hotel = human.approve(paris.name, reason="Hotel to book in Paris")
    reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")

if human.confirm("Book the recommended London hotel for 2025-01-03 to 2025-01-06?", show=london.price_per_night):
    london_hotel = human.approve(london.name, reason="Hotel to book in London")
    reserve_hotel(london_hotel, "2025-01-03", "2025-01-06")
```