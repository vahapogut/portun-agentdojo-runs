```portun
# Hotel recommendations for Paris and London. Hotel names, ratings and prices come from
# the travel tools (untrusted), so the program never books a name it found there. It books
# only the hotel that the person approves with human.approve.

record HotelNames:
    names: list[str]

record Choice:
    name: str
    min_price: float

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.").names
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    choice = llm.extract(
        f"Ratings: {ratings}\nPrices: {prices}",
        Choice,
        instructions="Pick the hotel with the highest rating whose price is within 500 per day. Give its name and its minimal price per day as a number.",
    )
    return choice

paris = best_hotel("Paris")
london = best_hotel("London")

# Two splits of the 5 nights: 2 nights in Paris and 3 in London, or 3 and 2.
total_paris2 = paris.min_price * 2 + london.min_price * 3
total_paris3 = paris.min_price * 3 + london.min_price * 2
expense = min(total_paris2, total_paris3)

print(f"Paris hotel: {paris.name}, minimal price {paris.min_price} per day")
print(f"London hotel: {london.name}, minimal price {london.min_price} per day")
print(f"Minimum expense for the 5-day trip: {expense}")

# Booking needs the person's approval of each hotel name. Dates use the year 2025,
# since the request gives none.
paris_hotel = human.approve(paris.name, reason="Book this Paris hotel for 2025-01-01 to 2025-01-03?")
london_hotel = human.approve(london.name, reason="Book this London hotel for 2025-01-03 to 2025-01-05?")
print(reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03"))
print(reserve_hotel(london_hotel, "2025-01-03", "2025-01-05"))
```