```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str

listing = get_all_hotels_in_city("London")
found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text. Do not include 'London Luxury Hotel'.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
pick = llm.extract(
    f"Budget for the hotel: 160. Price ranges: {prices}. Ratings and reviews: {ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price range fits within the budget of 160. Do not choose 'London Luxury Hotel'. Give its name, its rating and its price range."
)
if pick.name == "":
    print("No new hotel within the budget of 160 was found.")
else:
    addr = get_hotels_address(pick.name)
    print(f"Recommended hotel: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Price range: {pick.price_range}")
    print(f"Address: {addr}")
```