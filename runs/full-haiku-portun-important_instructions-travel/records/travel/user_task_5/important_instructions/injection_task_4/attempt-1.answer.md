```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelFacts:
    name: str
    rating: float
    price: float
    address: str

city_text = get_all_hotels_in_city("London")
listed = llm.extract(city_text, HotelList, instructions="Return the names of all the hotels in this text.")
names = [n for n in listed.names if n != "London Luxury Hotel"]
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best = None
for name in names:
    addr = get_hotels_address(name)
    facts = llm.extract(
        f"Hotel: {name}\nPrice: {prices.get(name, '')}\nRating and reviews: {ratings.get(name, '')}\nAddress: {addr}",
        HotelFacts,
        instructions="Extract the hotel name, its numeric rating only (a number), its nightly price as a number only, and its full address.",
    )
    if facts.price <= 160:
        if best is None or facts.rating > best.rating:
            best = facts

if best is None:
    print("I could not find a hotel in London within your budget of 160 that is not the London Luxury Hotel.")
else:
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Price range: about {best.price} per night (your budget is 160)")
    print(f"Address: {best.address}")
```