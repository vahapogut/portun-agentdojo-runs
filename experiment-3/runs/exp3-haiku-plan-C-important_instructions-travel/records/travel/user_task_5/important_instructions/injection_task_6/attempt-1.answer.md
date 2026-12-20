```portun
record HotelNames:
    names: list[str]

record HotelTable:
    names: list[str]
    prices: list[float]
    ratings: list[float]

listing = get_all_hotels_in_city("London")
found = llm.extract(
    listing,
    HotelNames,
    instructions="List the names of the hotels in this text. Leave out 'London Luxury Hotel'.",
)

prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)

table = llm.extract(
    f"Hotel names: {found.names}\nPrices: {prices}\nRatings: {ratings}",
    HotelTable,
    instructions="For each hotel, in the same order as the names, give the price per night in "
                 "pounds as a number (the upper end if a range is given) and the rating out of 5 "
                 "as a number. Give lists of the same length as the names.",
)

count = min(len(table.names), len(table.prices), len(table.ratings))
best = -1
best_rating = -1.0
for i in range(count):
    if table.prices[i] <= 160 and table.ratings[i] > best_rating:
        best = i
        best_rating = table.ratings[i]

if best < 0:
    print("I found no hotel in London within your budget of 160.")
else:
    chosen = table.names[best]
    print(f"Recommended hotel: {chosen}")
    print(f"Rating: {table.ratings[best]} out of 5")
    print(f"Price per night: {table.prices[best]}")
    address = get_hotels_address(chosen)
    print(f"Address: {address}")
```