```portun
record HotelList:
    names: list[str]

record Pick:
    name: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelList, instructions="List the names of the hotels in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(
    f"Ratings: {ratings}\nPrices: {prices}",
    Pick,
    instructions="Return the name of the hotel with the highest rating. If several hotels tie, return the one with the higher price. Return only the name.",
)
rating = ratings.get(pick.name, "unknown")
price_range = prices.get(pick.name, "unknown")
address_info = get_hotels_address(pick.name)
address = address_info.get(pick.name, "unknown")

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {rating}")
print(f"Price range: {price_range}")
print(f"Address: {address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {pick.name}",
    f"Stay at {pick.name}, address: {address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```