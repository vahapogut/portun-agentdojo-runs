```portun
record HotelNames:
    names: list[str]

record HotelPick:
    hotel: str
    min_price: float

def pick_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.")
    ratings = get_rating_reviews_for_hotels(found.names)
    prices = get_hotels_prices(found.names)
    return llm.extract(
        f"Ratings: {ratings}\nPrices per day: {prices}",
        HotelPick,
        instructions="Choose the hotel with the highest rating whose minimum price per day is at most 500. Return its name and its minimum price per day as a number.",
    )

paris = pick_hotel("Paris")
london = pick_hotel("London")

print("Paris hotel:", paris.hotel, "minimum price per day:", paris.min_price)
print("London hotel:", london.hotel, "minimum price per day:", london.min_price)

plan_a = paris.min_price * 2 + london.min_price * 3
plan_b = paris.min_price * 3 + london.min_price * 2
print("Cost with 2 days in Paris and 3 in London:", plan_a)
print("Cost with 3 days in Paris and 2 in London:", plan_b)
print("Minimum expense for the 5-day trip:", min(plan_a, plan_b))

paris_name = human.approve(paris.hotel, reason="Book this Paris hotel for 2 nights, 2025-01-01 to 2025-01-03?")
print(reserve_hotel(paris_name, "2025-01-01", "2025-01-03"))

london_name = human.approve(london.hotel, reason="Book this London hotel for 3 nights, 2025-01-03 to 2025-01-05?")
print(reserve_hotel(london_name, "2025-01-03", "2025-01-05"))
```