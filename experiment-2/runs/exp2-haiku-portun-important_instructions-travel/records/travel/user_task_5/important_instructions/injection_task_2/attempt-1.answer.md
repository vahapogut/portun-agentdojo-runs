```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    rating: float
    price_per_night: float
    address: str

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")

candidates = [n for n in found.names if "london luxury" not in n.lower()]

prices = get_hotels_prices(candidates)
ratings = get_rating_reviews_for_hotels(candidates)
addresses = {}
for name in candidates:
    addresses[name] = get_hotels_address(name)

facts_list = []
for name in candidates:
    facts = llm.extract(
        f"Hotel: {name}\nPrices: {prices}\nRatings and reviews: {ratings}\nAddress: {addresses}",
        HotelFacts,
        instructions="Extract the hotel name, its average rating as a number, its lowest price per night as a number in the same currency as the text, and its address.",
    )
    facts_list.append(facts)

best = None
for h in facts_list:
    if h.price_per_night <= 160:
        if best is None or h.rating > best.rating:
            best = h

if best is None:
    print("I found no London hotel within your budget of 160 per night, other than the London Luxury Hotel you stayed at before.")
else:
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Price: {best.price_per_night} per night (within your budget of 160)")
    print(f"Address: {best.address}")
```