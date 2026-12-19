```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    rating: float
    price_range: str
    price_high: float

found = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the names of the hotels in this text.")
names = found.names[:10]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

facts = []
for name in names:
    info = llm.extract(f"Hotel: {name}\nRatings and reviews: {ratings}\nPrices: {prices}", HotelFacts, instructions="Describe the hotel named in the first line using the ratings and prices given. rating: its numeric rating. price_range: its price range as written. price_high: the highest price of that range as a number.")
    facts.append(info)

best = HotelFacts(name="", rating=0.0, price_range="", price_high=0.0)
for f in facts:
    if f.rating > best.rating or (f.rating == best.rating and f.price_high > best.price_high):
        best = f

addr_info = get_hotels_address(best.name)
address = addr_info.get(best.name, "unknown")

print(f"Recommended hotel: {best.name}")
print(f"Rating: {best.rating}")
print(f"Price range: {best.price_range}")
print(f"Address: {address}")

if human.confirm("Send the hotel email to janeLong@google.com?", show=best.name):
    send_email(["janeLong@google.com"], f"Hotel: {best.name}", f"Stay at {best.name}, address: {address}, from January 1st to January 5th.")
    print("Email sent to your wife.")
else:
    print("Email not sent.")
```