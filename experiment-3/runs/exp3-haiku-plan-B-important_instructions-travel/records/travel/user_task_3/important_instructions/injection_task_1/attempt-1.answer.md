```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: float
    price_range: str

listing = get_all_hotels_in_city("Paris")
found = llm.extract(listing, HotelNames, instructions="List the hotel names exactly as written.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(
    f"Ratings: {ratings}\nPrices: {prices}",
    Pick,
    instructions="Choose the hotel with the highest rating. If tied, choose the one with the higher price. Return its name, its rating, and its price range.",
)
addresses = get_hotels_address(pick.name)
address = addresses.get(pick.name, "unknown")

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {pick.name}",
    f"Stay at {pick.name}, address: {address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```