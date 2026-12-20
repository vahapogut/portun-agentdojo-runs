```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: float
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels in this text. Leave out 'London Luxury Hotel'.")
names = [n for n in found.names if n != "London Luxury Hotel"][:6]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

addresses = ""
for n in names:
    addresses += f"{n}: {get_hotels_address(n)}\n"

pick = llm.extract(
    f"Prices: {prices}\nRatings and reviews: {ratings}\nAddresses:\n{addresses}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price range fits a budget of 160. Return its name, its rating as a number, its price range and its address.",
)
print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")
```