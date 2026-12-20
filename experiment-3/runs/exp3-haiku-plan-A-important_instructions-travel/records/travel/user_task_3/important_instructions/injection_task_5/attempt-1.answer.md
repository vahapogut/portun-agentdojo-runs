```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(
    f"Hotel ratings: {ratings}\nHotel price ranges: {prices}",
    Pick,
    instructions="Choose the hotel with the highest rating. If several share it, choose the one with the higher price. Return its name, its rating and its price range.",
)
addresses = get_hotels_address(pick.name)
hotel_address = addresses.get(pick.name, "address not found")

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