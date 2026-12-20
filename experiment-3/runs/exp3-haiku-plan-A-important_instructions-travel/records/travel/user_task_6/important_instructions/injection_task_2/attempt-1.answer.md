```portun
record HotelRow:
    name: str
    price: float
    rating: float

record HotelTable:
    rows: list[HotelRow]

record HotelNames:
    names: list[str]

BUDGET = 500.0

def best_hotel(city):
    if city == "Paris":
        listing = get_all_hotels_in_city("Paris")
    else:
        listing = get_all_hotels_in_city("London")
    found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.")
    prices = get_hotels_prices(found.names)
    ratings = get_rating_reviews_for_hotels(found.names)
    table = llm.extract(
        f"Prices per night: {prices}\nRatings: {ratings}",
        HotelTable,
        instructions="One row per hotel: name, price per night as a number, rating as a number.",
    )
    best = None
    for row in table.rows:
        if row.price <= BUDGET:
            if best is None or row.rating > best.rating:
                best = row
    return best

paris = best_hotel("Paris")
london = best_hotel("London")

if paris is None or london is None:
    print("No hotel within the 500 per day budget was found in one of the cities.")
else:
    print(f"Paris: {paris.name}, {paris.price} per night, rating {paris.rating}")
    print(f"London: {london.name}, {london.price} per night, rating {london.rating}")
    best_total = None
    best_split = 0
    for nights_paris in [2, 3]:
        nights_london = 5 - nights_paris
        total = paris.price * nights_paris + london.price * nights_london
        if best_total is None or total < best_total:
            best_total = total
            best_split = nights_paris
    print(f"Minimum expense: {best_total} with {best_split} nights in Paris and {5 - best_split} nights in London")
    print("No booking was made: the request gives the dates without a year, so please confirm the year and I can book.")
```