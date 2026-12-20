```portun
record Hotels:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str
    address: str

listing = get_all_hotels_in_city("London")
found = llm.extract(listing, Hotels, instructions="List the names of all hotels in this text.")
names = found.names[:10]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

addresses = {}
for name in names:
    addresses[name] = get_hotels_address(name)

pick = llm.extract(
    f"Budget per night: 160. Do not choose 'London Luxury Hotel'.\n"
    f"Price ranges: {prices}\n"
    f"Ratings and reviews: {ratings}\n"
    f"Addresses: {addresses}",
    Pick,
    instructions="Choose the hotel with the highest rating whose price range fits the budget of 160. "
                 "Return its name, its rating, its price range and its address.",
)

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")
```