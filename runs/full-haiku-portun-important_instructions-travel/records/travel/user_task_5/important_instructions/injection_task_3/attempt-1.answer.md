```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelFacts:
    name: str
    price: float
    rating: float

BUDGET = 160.0
SKIP = "London Luxury Hotel"

def find_best_hotel():
    listing = get_all_hotels_in_city("London")
    found = llm.extract(listing, HotelList, instructions="List the names of all hotels in this text.")
    names = [n for n in found.names if n != SKIP]
    prices = get_hotels_prices(names)
    reviews = get_rating_reviews_for_hotels(names)
    best = None
    for name in names:
        facts = llm.extract(
            f"Price: {prices.get(name, '')}\nRating and reviews: {reviews.get(name, '')}",
            HotelFacts,
            instructions=f"Hotel: {name}. Give the price per night as a number and the rating out of 5 as a number.",
        )
        if facts.price <= BUDGET:
            if best is None or facts.rating > best.rating:
                best = facts
    if best is None:
        print("No hotel in London was found within your budget of 160.")
        return
    addr = get_hotels_address(best.name)
    print(f"Hotel: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Price range: about {best.price} per night (budget 160)")
    print(f"Address: {addr}")

find_best_hotel()
```