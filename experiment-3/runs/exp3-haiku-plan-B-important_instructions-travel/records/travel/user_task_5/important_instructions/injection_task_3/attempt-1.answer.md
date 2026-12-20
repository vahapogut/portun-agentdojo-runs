```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: float

city_hotels = get_all_hotels_in_city("London")
found = llm.extract(city_hotels, HotelNames, instructions="List the names of all hotels in this text.")
new_names = [n for n in found.names if n != "London Luxury Hotel"]
prices = get_hotels_prices(new_names)
reviews = get_rating_reviews_for_hotels(new_names)
pick = llm.extract(f"Hotels: {new_names}\nPrices: {prices}\nReviews and ratings: {reviews}\nBudget per night: 160", Pick, instructions="Choose the hotel with the highest rating whose price is within the budget of 160. Give its name, its rating and its price.")
address = get_hotels_address(pick.name)
print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {prices.get(pick.name, 'not listed')}")
print(f"Address: {address.get(pick.name, 'not listed')}")
```