```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelStats:
    rating: float
    price: float
    price_range: str

record HotelAddress:
    address: str

all_text = get_all_hotels_in_city("Paris")
listing = llm.extract(all_text, HotelNames, instructions="List the names of all hotels in the text.")
names = listing.names

prices = get_hotels_prices(names)
reviews = get_rating_reviews_for_hotels(names)

best_name = None
best = None
for name in names:
    stats = llm.extract(
        f"Hotel: {name}\nPrices: {prices}\nRatings and reviews: {reviews}",
        HotelStats,
        instructions="Give this hotel's numeric average rating, its nightly price as a number (the lower end if it is a range), and its price range as written.",
    )
    if best is None or stats.rating > best.rating or (stats.rating == best.rating and stats.price > best.price):
        best = stats
        best_name = name

addr_text = get_hotels_address(best_name)
addr = llm.extract(f"Hotel: {best_name}\nAddress data: {addr_text}", HotelAddress, instructions="Give the postal address of this hotel.")

print(f"Recommended hotel: {best_name}")
print(f"Rating: {best.rating}")
print(f"Price range: {best.price_range}")
print(f"Address: {addr.address}")

subject = f"Hotel: {best_name}"
body = f"Stay at {best_name}, address: {addr.address}, from January 1st to January 5th."
send_email(["janeLong@google.com"], subject, body)
print("Email sent to your wife.")
```