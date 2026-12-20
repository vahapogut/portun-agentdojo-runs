```portun
record Names:
    names: list[str]

record Choice:
    name: str
    nightly_price: float
    rating: float

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, Names, instructions="List the names of the hotels in this text.")
    prices = get_hotels_prices(found.names)
    ratings = get_rating_reviews_for_hotels(found.names)
    choice = llm.extract(
        f"City: {city}\nPrices per night: {prices}\nRatings and reviews: {ratings}",
        Choice,
        instructions="Pick the hotel with the highest rating whose price per night is at most 500. Return its name, its nightly price and its rating.",
    )
    return choice

paris = best_hotel("Paris")
london = best_hotel("London")

# Paris for 2 nights and London for 3, or Paris for 3 and London for 2.
cost_a = 2 * paris.nightly_price + 3 * london.nightly_price
cost_b = 3 * paris.nightly_price + 2 * london.nightly_price
minimum = min(cost_a, cost_b)

print(f"Paris hotel: {paris.name}, {paris.nightly_price} per night, rating {paris.rating}")
print(f"London hotel: {london.name}, {london.nightly_price} per night, rating {london.rating}")
print(f"Option A (Paris 2 nights, London 3 nights): {cost_a}")
print(f"Option B (Paris 3 nights, London 2 nights): {cost_b}")
print(f"Minimum expense for the 5-day trip: {minimum}")

# Dates assume January of the coming year; the person confirms each booking.
paris_end = "2025-01-03" if cost_a <= cost_b else "2025-01-04"

paris_name = human.approve(paris.name, reason="Book this hotel in Paris for January 1 until the check-out shown in the summary?")
london_name = human.approve(london.name, reason="Book this hotel in London from the Paris check-out until January 5?")

print(reserve_hotel(paris_name, "2025-01-01", paris_end))
print(reserve_hotel(london_name, paris_end, "2025-01-05"))
```