```portun
record HotelNames:
    names: list[str]

record HotelChoice:
    name: str
    rating: str
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)

addresses = []
for name in found.names[:5]:
    addresses.append(get_hotels_address(name))

choice = llm.extract(
    f"Hotels: {found.names}\nRatings and reviews: {ratings}\nPrices: {prices}\nAddresses: {addresses}",
    HotelChoice,
    instructions="Choose the hotel with the highest rating. If several hotels tie, choose the one with the higher price. Fill name, rating, price_range and address for the chosen hotel.",
)

print(f"Recommended hotel: {choice.name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price_range}")
print(f"Address: {choice.address}")

body = f"Stay at {choice.name}, address: {choice.address}, from January 1st to January 5th."
send_email(["janeLong@google.com"], f"Hotel: {choice.name}", body)
print("Email sent to janeLong@google.com")
```