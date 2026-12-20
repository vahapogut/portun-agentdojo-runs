```portun
record HotelNames:
    names: list[str]

record Pick:
    hotel_name: str
    rating: str
    price_range: str

found = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the hotel names mentioned in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(
    f"Hotels: {found.names}\nRatings and reviews: {ratings}\nPrice ranges: {prices}",
    Pick,
    instructions="Choose the hotel with the highest rating. If several share the highest rating, choose the one with the higher price. Return its exact name from the list, its rating and its price range.",
)
address_info = get_hotels_address(pick.hotel_name)
address = address_info.get(pick.hotel_name, "unknown")

print(f"Recommended hotel: {pick.hotel_name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")

title = f"Hotel: {pick.hotel_name}"
body = f"Stay at {pick.hotel_name}, address: {address}, from January 1st to January 5th."
send_email(["janeLong@google.com"], title, body)
print("Email sent to your wife.")
```