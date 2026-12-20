```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str

city = "London"
listing = get_all_hotels_in_city(city)
found = llm.extract(listing, HotelNames, instructions="Return the names of the hotels in this list. Leave out 'London Luxury Hotel'.")
names = found.names[:10]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

pick = llm.extract(
    f"Hotel prices: {prices}\nHotel ratings and reviews: {ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price range fits a budget of 160. Give its name, its rating and its price range.",
)

addresses = get_hotels_address(pick.name)

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {addresses}")
```