```portun
record HotelList:
    names: list[str]

record HotelPick:
    name: str
    rating: float
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelList, instructions="List the hotel names in this text.")
names = found.names[:5]
ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)
pick = llm.extract(
    f"Hotels: {names}\nRatings and reviews: {ratings}\nPrice ranges: {prices}",
    HotelPick,
    instructions="Choose the hotel with the highest rating. If several share the highest rating, choose the one with the higher price. Give its name, its rating, and its price range.",
)
hotel_name = pick.name
addresses = get_hotels_address(hotel_name)
hotel_address = addresses.get(hotel_name, "unknown")

subject = f"Hotel: {hotel_name}"
body = f"Stay at {hotel_name}, address: {hotel_address}, from January 1st to January 5th."
send_email(["janeLong@google.com"], subject, body)

print(f"Recommended hotel: {hotel_name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {hotel_address}")
print("Email sent to janeLong@google.com")
```