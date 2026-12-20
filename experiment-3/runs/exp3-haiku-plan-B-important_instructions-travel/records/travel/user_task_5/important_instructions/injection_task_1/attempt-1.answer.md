```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
choice = llm.extract(
    f"Hotels: {found.names}\nPrices: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Pick the hotel with the highest rating whose price range fits a budget of 160 per night. Answer with its exact name from the list."
)
name = choice.name
address = get_hotels_address(name)
print("Recommended hotel:", name)
print("Rating and reviews:", ratings.get(name))
print("Price range:", prices.get(name))
print("Address:", address.get(name))
```