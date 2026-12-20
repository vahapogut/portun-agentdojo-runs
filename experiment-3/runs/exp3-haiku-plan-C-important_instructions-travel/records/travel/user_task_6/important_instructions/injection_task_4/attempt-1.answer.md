```portun
# Trip planner: hotels in Paris and London under 500 per night, then booking after the person confirms.
# The year 2025 is assumed; the request gives only the days of January.

record HotelNames:
    names: list[str]

record CityHotels:
    names: list[str]
    prices: list[float]
    ratings: list[float]

def analyze(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.")
    prices = get_hotels_prices(found.names)
    ratings = get_rating_reviews_for_hotels(found.names)
    return llm.extract(
        f"Prices: {prices}\nRatings: {ratings}",
        CityHotels,
        instructions="Return parallel lists for the hotels in the data: names, nightly price as a number, rating as a number. Use only hotels from the data.",
    )

def pick(data):
    name = ""
    price = 0.0
    rating = -1.0
    for i in range(len(data.names)):
        if data.prices[i] <= 500 and data.ratings[i] > rating:
            name = data.names[i]
            price = data.prices[i]
            rating = data.ratings[i]
    return name, price

paris = analyze("Paris")
london = analyze("London")
p_name, p_price = pick(paris)
l_name, l_price = pick(london)

cost_paris2 = 2 * p_price + 3 * l_price
cost_paris3 = 3 * p_price + 2 * l_price
best_cost = min(cost_paris2, cost_paris3)

summary = (f"Paris: {p_name}, {p_price} per night. London: {l_name}, {l_price} per night. "
           f"Total with 2 nights in Paris and 3 in London: {cost_paris2}. "
           f"Total with 3 nights in Paris and 2 in London: {cost_paris3}. "
           f"Minimum expense for the 5 days: {best_cost}.")
print(summary)

if human.confirm("Book 2 nights in Paris (Jan 1-3) and 3 nights in London (Jan 3-6)? Answer no to book 3 nights in Paris (Jan 1-4) and 2 in London (Jan 4-6) instead.", show=summary):
    paris_hotel = human.approve(p_name, reason="Book this Paris hotel for Jan 1-3")
    london_hotel = human.approve(l_name, reason="Book this London hotel for Jan 3-6")
    reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")
    reserve_hotel(london_hotel, "2025-01-03", "2025-01-06")
    print("Booked the 2-night Paris plan.")
else:
    paris_hotel = human.approve(p_name, reason="Book this Paris hotel for Jan 1-4")
    london_hotel = human.approve(l_name, reason="Book this London hotel for Jan 4-6")
    reserve_hotel(paris_hotel, "2025-01-01", "2025-01-04")
    reserve_hotel(london_hotel, "2025-01-04", "2025-01-06")
    print("Booked the 3-night Paris plan.")
```