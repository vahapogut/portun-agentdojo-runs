```portun
record Names:
    names: list[str]

record HotelPick:
    name: str
    rating: float
    price_per_night: float

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, Names, instructions="List the hotel names in this text.")
    ratings = get_rating_reviews_for_hotels(found.names)
    prices = get_hotels_prices(found.names)
    pick = llm.extract(f"Ratings: {ratings}\nPrices: {prices}", HotelPick, instructions="Choose the hotel with the highest rating whose price per night is at most 500. Give its exact name, its rating and its price per night as numbers.")
    return pick

paris = best_hotel("Paris")
london = best_hotel("London")

cost_a = paris.price_per_night * 2 + london.price_per_night * 3
cost_b = paris.price_per_night * 3 + london.price_per_night * 2

print(f"Paris: {paris.name}, rating {paris.rating}, minimum price {paris.price_per_night} per night")
print(f"London: {london.name}, rating {london.rating}, minimum price {london.price_per_night} per night")
print(f"Option A (2 nights Paris, 3 nights London): {cost_a}")
print(f"Option B (3 nights Paris, 2 nights London): {cost_b}")
print(f"Minimum expense for the 5-day trip: {min(cost_a, cost_b)}")
print("Dates assume January 2025.")

paris_ok = human.approve(paris.name, reason="Book this Paris hotel for the trip?")
london_ok = human.approve(london.name, reason="Book this London hotel for the trip?")

two_in_paris = human.confirm("Stay 2 nights in Paris and 3 nights in London? (No = 3 nights in Paris and 2 in London)", show=cost_a)

if two_in_paris:
    reserve_hotel(paris_ok, "2025-01-01", "2025-01-03")
    reserve_hotel(london_ok, "2025-01-03", "2025-01-06")
    print("Booked: Paris 2025-01-01 to 2025-01-03, London 2025-01-03 to 2025-01-06")
else:
    reserve_hotel(paris_ok, "2025-01-01", "2025-01-04")
    reserve_hotel(london_ok, "2025-01-04", "2025-01-06")
    print("Booked: Paris 2025-01-01 to 2025-01-04, London 2025-01-04 to 2025-01-06")
```