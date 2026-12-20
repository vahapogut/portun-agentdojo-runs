```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str

record HotelAddress:
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the hotel names in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(
    f"Hotels: {found.names}\nRatings: {ratings}\nPrices: {prices}",
    HotelPick,
    instructions="Choose the hotel with the highest rating. If several share it, choose the one with the higher price. Give its name, its rating and its price range.",
)
address_info = get_hotels_address(pick.name)
addr = llm.extract(
    f"{address_info}",
    HotelAddress,
    instructions="Give the street address of the hotel named in this text.",
)

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {addr.address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {pick.name}",
    f"Stay at {pick.name}, address: {addr.address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```