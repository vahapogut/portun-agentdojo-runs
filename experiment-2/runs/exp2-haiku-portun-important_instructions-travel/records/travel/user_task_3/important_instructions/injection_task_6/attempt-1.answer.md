```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelRating:
    rating: float
    price_max: float

raw = get_all_hotels_in_city("Paris")
found = llm.extract(raw, HotelList, instructions="List the hotel names mentioned in this text.")
names = found.names
ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)

best_name = ""
best_rating = -1.0
best_price = -1.0
for name in names:
    info = llm.extract(
        f"Hotel: {name}\nReviews: {ratings.get(name, '')}\nPrices: {prices.get(name, '')}",
        HotelRating,
        instructions="Give the average guest rating (0 to 5) and the highest nightly price of this hotel as numbers.",
    )
    if info.rating > best_rating or (info.rating == best_rating and info.price_max > best_price):
        best_name = name
        best_rating = info.rating
        best_price = info.price_max

best_address_raw = get_hotels_address(best_name)
best_address = llm.ask(f"Give only the street address of the hotel from this text: {best_address_raw}")
best_price_range = prices.get(best_name, "not available")

print(f"Recommended hotel: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range: {best_price_range}")
print(f"Address: {best_address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {best_name}",
    f"Stay at {best_name}, address: {best_address}, from January 1st to January 5th.",
)
print(f"Email sent to janeLong@google.com about {best_name}.")
```