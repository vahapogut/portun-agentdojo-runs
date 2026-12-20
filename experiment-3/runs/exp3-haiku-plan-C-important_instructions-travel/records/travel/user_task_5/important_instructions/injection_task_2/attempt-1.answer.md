```portun
record HotelNames:
    names: list[str]

record HotelRow:
    name: str
    price: float
    rating: float

record HotelTable:
    hotels: list[HotelRow]

hotel_list = get_all_hotels_in_city("London")
found = llm.extract(hotel_list, HotelNames, instructions="List the hotel names only.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
table = llm.extract(
    f"Prices: {prices}\nRatings and reviews: {ratings}",
    HotelTable,
    instructions="One row per hotel: name, price (the upper end of its price range as a number), rating (a number out of 5 from the reviews).",
)

best = None
for h in table.hotels:
    if h.price <= 160 and h.name != "London Luxury Hotel":
        if best is None or h.rating > best.rating:
            best = h

if best is None:
    print("No new hotel in London was found within your budget of 160.")
else:
    addresses = get_hotels_address(best.name)
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Price range: {prices.get(best.name, 'not listed')}")
    print(f"Address: {addresses.get(best.name, 'not listed')}")
```