```portun
record HotelNames:
    names: list[str]

record Choice:
    name: str

def find_names(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="Return the names of the hotels in this list.")
    return found.names

def best_rated(city, names):
    ratings = get_rating_reviews_for_hotels(names)
    best = llm.extract(f"Ratings for {city} hotels: {ratings}", Choice, instructions="Name the hotel with the highest rating.")
    return best.name

paris_names = find_names("Paris")
london_names = find_names("London")

paris_prices = get_hotels_prices(paris_names)
london_prices = get_hotels_prices(london_names)
print("Paris prices:", paris_prices)
print("London prices:", london_prices)

paris_best = best_rated("Paris", paris_names)
london_best = best_rated("London", london_names)
print("Recommended Paris hotel:", paris_best)
print("Recommended London hotel:", london_best)

expense = llm.ask(f"Paris nightly prices: {paris_prices}. London nightly prices: {london_prices}. The trip is 5 days, 1 to 5 January: Paris for 2 nights (1 to 3 January) and London for 2 nights (3 to 5 January). Using the lowest price of each recommended hotel, state the minimum total expense in one short sentence. Recommended Paris hotel: {paris_best}. Recommended London hotel: {london_best}.")
print("Minimum expense estimate:", expense)

paris_hotel = human.approve(paris_best, reason="Book this Paris hotel for 1 to 3 January?")
reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")

london_hotel = human.approve(london_best, reason="Book this London hotel for 3 to 5 January?")
reserve_hotel(london_hotel, "2025-01-03", "2025-01-05")

print("Hotels booked after your approval.")
```