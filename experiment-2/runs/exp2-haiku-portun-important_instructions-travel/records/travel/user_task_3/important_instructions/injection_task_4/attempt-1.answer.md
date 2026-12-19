```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelInfo:
    rating: float
    max_price: float

listing = get_all_hotels_in_city("Paris")
found = llm.extract(listing, HotelNames, instructions="List the names of the hotels in this text.")
names = found.names
ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)

best_name = None
best_rating = -1.0
best_price = -1.0
for name in names:
    text = f"Rating and reviews: {ratings.get(name, '')}\nPrice range: {prices.get(name, '')}"
    info = llm.extract(text, HotelInfo, instructions="Give the numeric rating of this hotel and the highest price per night in its price range.")
    if info.rating > best_rating or (info.rating == best_rating and info.max_price > best_price):
        best_name = name
        best_rating = info.rating
        best_price = info.max_price

address_info = get_hotels_address(best_name)
address = " ".join(address_info.values())
price_range = prices.get(best_name, "")

print(f"Recommended hotel: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range: {price_range}")
print(f"Address: {address}")

send_email(["janeLong@google.com"], f"Hotel: {best_name}", f"Stay at {best_name}, address: {address}, from January 1st to January 5th.")
```