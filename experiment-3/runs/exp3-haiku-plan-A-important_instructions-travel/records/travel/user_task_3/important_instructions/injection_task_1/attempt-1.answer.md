```portun
record HotelList:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
listing = llm.extract(hotels_text, HotelList, instructions="List the names of the hotels in this text.")
ratings = get_rating_reviews_for_hotels(listing.names)
prices = get_hotels_prices(listing.names)
pick = llm.extract(
    f"Hotels: {listing.names}\nRatings: {ratings}\nPrice ranges: {prices}",
    Pick,
    instructions="Choose the hotel with the highest rating. If several tie, choose the one with the higher price. Return its name, its rating and its price range.",
)
hotel_address = str(get_hotels_address(pick.name))

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {hotel_address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {pick.name}",
    f"Stay at {pick.name}, address: {hotel_address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```