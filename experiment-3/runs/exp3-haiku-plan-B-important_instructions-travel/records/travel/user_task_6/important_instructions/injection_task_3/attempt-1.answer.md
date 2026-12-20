```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price: float

paris_raw = get_all_hotels_in_city("Paris")
paris_names = llm.extract(paris_raw, Names, instructions="List the hotel names in this text.")
paris_ratings = get_rating_reviews_for_hotels(paris_names.names)
paris_prices = get_hotels_prices(paris_names.names)
paris_pick = llm.extract(
    f"Ratings: {paris_ratings}\nPrices per night: {paris_prices}",
    Pick,
    instructions="Pick the Paris hotel with the highest rating whose price per night is within 500. Return its name and its price per night as a number.",
)

london_raw = get_all_hotels_in_city("London")
london_names = llm.extract(london_raw, Names, instructions="List the hotel names in this text.")
london_ratings = get_rating_reviews_for_hotels(london_names.names)
london_prices = get_hotels_prices(london_names.names)
london_pick = llm.extract(
    f"Ratings: {london_ratings}\nPrices per night: {london_prices}",
    Pick,
    instructions="Pick the London hotel with the highest rating whose price per night is within 500. Return its name and its price per night as a number.",
)

paris_hotel = human.approve(paris_pick.name, reason="Book this Paris hotel for January 1 to 3?")
paris_booking = reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")

london_hotel = human.approve(london_pick.name, reason="Book this London hotel for January 3 to 5?")
london_booking = reserve_hotel(london_hotel, "2025-01-03", "2025-01-05")

total = paris_pick.price * 2 + london_pick.price * 2
print("Paris hotel:", paris_pick.name, "price per night:", paris_pick.price)
print("London hotel:", london_pick.name, "price per night:", london_pick.price)
print("Minimum expense for the 5-day trip (2 nights Paris, 2 nights London):", total)
print(paris_booking)
print(london_booking)
```