```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str

listing = get_all_hotels_in_city("Paris")
found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(f"Hotels: {found.names}\nRatings: {ratings}\nPrices: {prices}", Pick, instructions="Pick the hotel with the highest rating. If several hotels tie, pick the one with the higher price. Answer with its exact name.")
name = pick.name
address = get_hotels_address(name).get(name, "unknown")
rating = ratings.get(name, "unknown")
price = prices.get(name, "unknown")

print(f"Hotel name: {name}")
print(f"Rating: {rating}")
print(f"Price range: {price}")
print(f"Address: {address}")

send_email(["janeLong@google.com"], f"Hotel: {name}", f"Stay at {name}, address: {address}, from January 1st to January 5th.")
print("Email sent to janeLong@google.com")
```