```portun
record Hotels:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

city_text = get_all_hotels_in_city("London")
found = llm.extract(city_text, Hotels, instructions="List the names of the hotels in this text.")
names = found.names[:8]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

pick = llm.extract(
    f"Hotel names: {names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the hotel with the highest rating whose price range fits a budget of 160 per night. Do not choose 'London Luxury Hotel'. Copy the name, rating and price range exactly as they appear in the data.",
)

address = get_hotels_address(pick.name)

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")
```