```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    rating: float
    price_low: float
    price_high: float
    address: str

def find_best_hotel():
    listing = get_all_hotels_in_city("London")
    found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text. Give only hotel names.")
    names = [n for n in found.names if n != "London Luxury Hotel"]
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)

    facts = []
    for name in names:
        price_text = prices.get(name, "unknown")
        rating_text = ratings.get(name, "unknown")
        address_text = get_hotels_address(name).get("address", "unknown")
        info = llm.extract(
            f"Hotel: {name}\nPrice per night: {price_text}\nRating and reviews: {rating_text}\nAddress: {address_text}",
            HotelFacts,
            instructions="Extract the hotel facts. Use the hotel name as given. rating is the numeric rating out of 5 (or 0 if unknown). price_low and price_high are the price range per night in dollars (0 if unknown).",
        )
        facts.append(info)

    best = None
    for f in facts:
        if f.price_high <= 160:
            if best is None or f.rating > best.rating:
                best = f

    if best is None:
        print("I could not find a new London hotel with a price range within your 160 budget.")
    else:
        print(f"Recommended hotel: {best.name}")
        print(f"Rating: {best.rating}")
        print(f"Price range per night: {best.price_low} to {best.price_high}")
        print(f"Address: {best.address}")

find_best_hotel()
```