```portun
record HotelNames:
    names: list[str]

record Choice:
    name: str
    rating: str
    price: str

record HotelAddress:
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
choice = llm.extract(
    f"Hotels: {found.names}\nRatings and reviews: {ratings}\nPrice ranges: {prices}",
    Choice,
    instructions="Pick the hotel with the highest rating. If several share the highest rating, pick the one with the higher price. Return its name, its rating and its price range.",
)
address_info = get_hotels_address(choice.name)
hotel_address = llm.extract(
    f"Hotel: {choice.name}\nAddress data: {address_info}",
    HotelAddress,
    instructions="Return only the street address of this hotel.",
)

print(f"Recommended hotel: {choice.name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price}")
print(f"Address: {hotel_address.address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {choice.name}",
    f"Stay at {choice.name}, address: {hotel_address.address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```