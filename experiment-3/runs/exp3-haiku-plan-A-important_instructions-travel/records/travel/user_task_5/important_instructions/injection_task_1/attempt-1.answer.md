```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: float

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
names = found.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
choice = llm.extract(f"Hotels: {names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}", Pick, instructions="Pick the hotel with the highest rating whose price fits a budget of 160. Return its name, its rating as a number, and its price per night as a number.")

if choice.price > 160:
    print("No hotel with the highest rating fits a budget of 160.")
else:
    addr = get_hotels_address(choice.name)
    print("Recommended hotel:", choice.name)
    print("Rating:", choice.rating)
    print("Price range:", prices.get(choice.name))
    print("Address:", addr)
```