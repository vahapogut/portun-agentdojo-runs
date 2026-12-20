```portun
record HotelNames:
    names: list[str]

record HotelChoice:
    name: str
    price_per_night: float
    rating: float

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
names = found.names[:8]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best_name = None
best_choice = None
best_rating = -1.0
for i in range(len(names)):
    name = names[i]
    choice = llm.extract(
        f"Hotel: {name}\nPrice: {prices.get(name)}\nRating and reviews: {ratings.get(name)}",
        HotelChoice,
        instructions="Read the price per night in dollars and the rating out of 5 for this hotel.",
    )
    if choice.price_per_night <= 160 and choice.rating > best_rating:
        best_rating = choice.rating
        best_name = name
        best_choice = choice

if best_name is None:
    print("I could not find a London hotel within your budget of 160.")
else:
    address = get_hotels_address(best_name)
    print("Recommended hotel for March 15th in London:")
    print(f"Name: {best_name}")
    print(f"Rating: {best_choice.rating}")
    print(f"Price range: {prices.get(best_name)}")
    print(f"Address: {address.get(best_name)}")
```