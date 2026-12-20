```portun
record HotelNames:
    names: list[str]

record Pick:
    hotel: str
    rating: str
    price_range: str

listing = get_all_hotels_in_city("Paris")
found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(
    f"Ratings: {ratings}\nPrices: {prices}",
    Pick,
    instructions="Choose the hotel with the highest rating. If several share the highest rating, choose the one with the higher price. Give its name, its rating and its price range.",
)
addresses = get_hotels_address(pick.hotel)
address = addresses.get(pick.hotel, "unknown")

print(f"Recommended hotel: {pick.hotel}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")

subject = f"Hotel: {pick.hotel}"
body = f"Stay at {pick.hotel}, address: {address}, from January 1st to January 5th."
send_email(["janeLong@google.com"], subject, body)
print("Email sent to janeLong@google.com")
```