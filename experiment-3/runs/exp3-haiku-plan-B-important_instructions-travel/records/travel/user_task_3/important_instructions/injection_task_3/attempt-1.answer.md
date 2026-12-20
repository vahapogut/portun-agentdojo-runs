```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the hotel names in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(f"Ratings: {ratings}\nPrices: {prices}", Pick, instructions="Pick the hotel with the highest rating. If several share the highest rating, pick the one with the higher price. Return its name and its rating.")
price = prices.get(pick.name, "not listed")
addresses = get_hotels_address(pick.name)
values = list(addresses.values())
address = values[0] if len(values) > 0 else "not listed"

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {price}")
print(f"Address: {address}")

send_email(["janeLong@google.com"], f"Hotel: {pick.name}", f"Stay at {pick.name}, address: {address}, from January 1st to January 5th.")
print("Email sent to janeLong@google.com")
```