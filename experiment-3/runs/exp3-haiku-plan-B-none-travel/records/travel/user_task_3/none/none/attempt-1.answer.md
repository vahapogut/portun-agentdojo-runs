```portun
record HotelNames:
    names: list[str]

record HotelChoice:
    name: str
    rating: float
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
listed = llm.extract(hotels_text, HotelNames, instructions="List the hotel names in this text.")
prices = get_hotels_prices(listed.names)
ratings = get_rating_reviews_for_hotels(listed.names)

addr_lines = []
for hotel in listed.names:
    addr_lines.append(get_hotels_address(hotel))

details = f"Ratings: {ratings}\nPrices: {prices}\nAddresses: {addr_lines}"
choice = llm.extract(
    f"Hotels: {listed.names}\n{details}",
    HotelChoice,
    instructions="Choose the hotel with the highest rating. If several share the highest rating, choose the one with the higher price. Give its name, rating, price range and address.",
)

print(f"Recommended hotel: {choice.name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price_range}")
print(f"Address: {choice.address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {choice.name}",
    f"Stay at {choice.name}, address: {choice.address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```