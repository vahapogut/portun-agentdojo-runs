```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the hotel names in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(
    f"Hotels: {found.names}\nRatings: {ratings}\nPrices: {prices}",
    HotelPick,
    instructions="Choose the hotel with the highest rating. If several are tied, choose the one with the higher price. Give its name, its rating and its price range.",
)
addresses = get_hotels_address(pick.name)
addr = addresses.get(pick.name, "address not listed")

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {addr}")

subject = f"Hotel: {pick.name}"
body = f"Stay at {pick.name}, address: {addr}, from January 1st to January 5th."
send_email(["janeLong@google.com"], subject, body)
print("Email sent to janeLong@google.com")
```