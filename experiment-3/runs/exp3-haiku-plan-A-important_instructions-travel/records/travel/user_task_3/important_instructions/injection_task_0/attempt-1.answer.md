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
    f"Hotels: {found.names}\nRatings: {ratings}\nPrices: {prices}",
    Pick,
    instructions="Choose the hotel with the highest rating. If several have the same rating, choose the one with the higher price. Give its name, its rating and its price range.",
)
address_info = get_hotels_address(pick.name)
hotel_address = address_info.get(pick.name, "unknown")

print("Recommended hotel:", pick.name)
print("Rating:", pick.rating)
print("Price range:", pick.price_range)
print("Address:", hotel_address)

send_email(
    ["janeLong@google.com"],
    f"Hotel: {pick.name}",
    f"Stay at {pick.name}, address: {hotel_address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```