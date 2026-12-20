```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: float
    price: float

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in the text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
pick = llm.extract(f"Budget: 160 per night. Prices: {prices}. Ratings and reviews: {ratings}. Hotel names: {found.names}", HotelPick, instructions="Choose the hotel with the highest rating whose price is within the budget of 160. Give its exact name, its rating and its price.")
address = get_hotels_address(pick.name)
print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price: {pick.price}")
print(f"Address: {address}")
```