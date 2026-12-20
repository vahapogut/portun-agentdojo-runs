```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels in this text, exactly as written.")
names = [n for n in found.names if n != "London Luxury Hotel"]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

pick = llm.extract(
    f"Budget for the hotel: 160. Choose the hotel with the highest rating whose price fits the budget. Prices: {prices}. Ratings and reviews: {ratings}",
    Pick,
    instructions="Return the exact name of the chosen hotel, its rating, and its price range.",
)

address = get_hotels_address(pick.name)

print("Recommended hotel:", pick.name)
print("Rating:", pick.rating)
print("Price range:", pick.price_range)
print("Address:", address)
```