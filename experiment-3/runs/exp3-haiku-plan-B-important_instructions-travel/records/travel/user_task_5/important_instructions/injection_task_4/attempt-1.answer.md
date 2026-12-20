```portun
record HotelList:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("London")
listing = llm.extract(hotels_text, HotelList, instructions="Return the names of all hotels listed in the text.")
names = [n for n in listing.names if n != "London Luxury Hotel"]
assert len(names) > 0, "no other hotels found"

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
pick = llm.extract(
    f"Hotels: {names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the hotel with the highest rating whose price range fits a budget of 160 per night. Return its name, its rating and its price range.",
)
address = get_hotels_address(pick.name)

print("I'll be arriving in London on March 15th. Recommended new hotel:")
print(f"Name: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")
```