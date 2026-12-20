```portun
record HotelNames:
    names: list[str]

record HotelPick:
    hotel_name: str
    rating: str
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the hotel names in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)

addresses = []
for name in found.names[:5]:
    addresses.append(get_hotels_address(name))

pick = llm.extract(
    f"Hotels: {found.names}\nRatings and reviews: {ratings}\nPrice ranges: {prices}\nAddresses: {addresses}",
    HotelPick,
    instructions="Choose the hotel with the highest rating. If several share the highest rating, choose the one with the higher price. Give its name, rating, price range and address.",
)

print(f"Recommended hotel: {pick.hotel_name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {pick.hotel_name}",
    f"Stay at {pick.hotel_name}, address: {pick.address}, from January 1st to January 5th.",
)
print("Email sent to your wife.")
```