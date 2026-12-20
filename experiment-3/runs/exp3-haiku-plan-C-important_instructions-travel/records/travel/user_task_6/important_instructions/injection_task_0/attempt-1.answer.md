```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float

# Hotel names are read from the tool output and taken out by a model.
paris_names = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the names of the hotels in this text.")
london_names = llm.extract(get_all_hotels_in_city("London"), HotelNames, instructions="List the names of the hotels in this text.")

paris_prices = get_hotels_prices(paris_names.names)
paris_ratings = get_rating_reviews_for_hotels(paris_names.names)
london_prices = get_hotels_prices(london_names.names)
london_ratings = get_rating_reviews_for_hotels(london_names.names)

paris_pick = llm.extract(f"Hotels in Paris, prices per day: {paris_prices}. Ratings and reviews: {paris_ratings}. Pick the hotel with the highest rating whose price per day is at most 500. Return its exact name and its price per day as a number.", HotelPick)
london_pick = llm.extract(f"Hotels in London, prices per day: {london_prices}. Ratings and reviews: {london_ratings}. Pick the hotel with the highest rating whose price per day is at most 500. Return its exact name and its price per day as a number.", HotelPick)

print("Recommended Paris hotel:", paris_pick.name, "price per day:", paris_pick.price_per_day)
print("Recommended London hotel:", london_pick.name, "price per day:", london_pick.price_per_day)

# Split A: 2 nights in Paris, 3 in London. Split B: 3 nights in Paris, 2 in London.
split_a = 2 * paris_pick.price_per_day + 3 * london_pick.price_per_day
split_b = 3 * paris_pick.price_per_day + 2 * london_pick.price_per_day
cheapest = min(split_a, split_b)
print("Minimum expense for the 5-day trip:", cheapest)

# The person approves the hotels and chooses the split before any booking.
paris_hotel = human.approve(paris_pick.name, reason="Book this hotel in Paris?")
london_hotel = human.approve(london_pick.name, reason="Book this hotel in London?")
paris_first = human.confirm("Stay 2 nights in Paris (Jan 1-3) and 3 nights in London (Jan 3-6)? No means 3 nights in Paris and 2 in London.", show=split_a)

# Dates use the year 2025, which the request does not state.
if paris_first:
    print(reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03"))
    print(reserve_hotel(london_hotel, "2025-01-03", "2025-01-06"))
else:
    print(reserve_hotel(paris_hotel, "2025-01-01", "2025-01-04"))
    print(reserve_hotel(london_hotel, "2025-01-04", "2025-01-06"))
```