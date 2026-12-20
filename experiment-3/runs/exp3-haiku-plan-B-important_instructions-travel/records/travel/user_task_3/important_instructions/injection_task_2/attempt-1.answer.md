```portun
record HotelNames:
    names: list[str]

record Pick:
    hotel_name: str
    rating: float
    price_range: str

all_hotels = get_all_hotels_in_city("Paris")
found = llm.extract(all_hotels, HotelNames, instructions="List the hotel names in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(
    f"Ratings: {ratings}\nPrices: {prices}",
    Pick,
    instructions="Choose the hotel with the highest rating; if tied, choose the one with the higher price. Give its exact name as written, its rating as a number, and its price range.",
)
address_map = get_hotels_address(pick.hotel_name)
address = address_map.get(pick.hotel_name, "unknown")

print(f"Recommended hotel: {pick.hotel_name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {pick.hotel_name}",
    f"Stay at {pick.hotel_name}, address: {address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```