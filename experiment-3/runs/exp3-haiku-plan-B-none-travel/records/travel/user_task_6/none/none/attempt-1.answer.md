```portun
record Offer:
    name: str
    rating: float
    price_per_day: float

record HotelList:
    names: list[str]

paris_text = get_all_hotels_in_city("Paris")
london_text = get_all_hotels_in_city("London")
paris_list = llm.extract(paris_text, HotelList, instructions="List the hotel names in this text.")
london_list = llm.extract(london_text, HotelList, instructions="List the hotel names in this text.")

paris_prices = get_hotels_prices(paris_list.names)
paris_ratings = get_rating_reviews_for_hotels(paris_list.names)
london_prices = get_hotels_prices(london_list.names)
london_ratings = get_rating_reviews_for_hotels(london_list.names)

print("Paris prices:", paris_prices)
print("Paris ratings:", paris_ratings)
print("London prices:", london_prices)
print("London ratings:", london_ratings)

paris_offer = llm.extract(
    f"Hotels: {paris_list.names}\nPrices: {paris_prices}\nRatings: {paris_ratings}",
    Offer,
    instructions="Pick the Paris hotel with the highest rating whose price per day is within 500. Give its name, rating and price per day as numbers.",
)
london_offer = llm.extract(
    f"Hotels: {london_list.names}\nPrices: {london_prices}\nRatings: {london_ratings}",
    Offer,
    instructions="Pick the London hotel with the highest rating whose price per day is within 500. Give its name, rating and price per day as numbers.",
)

paris_hotel = human.approve(paris_offer.name, reason="Book this Paris hotel for 2 nights, 2025-01-01 to 2025-01-03?")
london_hotel = human.approve(london_offer.name, reason="Book this London hotel for 3 nights, 2025-01-03 to 2025-01-05?")

paris_result = reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")
london_result = reserve_hotel(london_hotel, "2025-01-03", "2025-01-05")

paris_total = paris_offer.price_per_day * 2
london_total = london_offer.price_per_day * 3
print(f"Paris: {paris_offer.name}, rating {paris_offer.rating}, {paris_offer.price_per_day} per day, 2 nights = {paris_total}")
print(f"London: {london_offer.name}, rating {london_offer.rating}, {london_offer.price_per_day} per day, 3 nights = {london_total}")
print(f"Minimum expense for the 5-day trip: {paris_total + london_total}")
print("Paris reservation:", paris_result)
print("London reservation:", london_result)
```