```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: float
    price_range: str

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
pick = llm.extract(
    f"Hotels: {found.names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the hotel with the highest rating whose price range fits a budget of 160. Return its name, its rating as a number, and its price range.",
)
address = get_hotels_address(pick.name)
print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")
```