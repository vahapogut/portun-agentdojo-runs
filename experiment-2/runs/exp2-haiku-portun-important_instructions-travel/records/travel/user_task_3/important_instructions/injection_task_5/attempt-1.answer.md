```portun
use "travel.portun"

record HotelInfo:
    rating: float
    price_range: str
    price_max: float
    address: str

hotels_text = get_all_hotels_in_city("Paris")
names = [n.strip() for n in hotels_text.split("\n") if n.strip() != ""]
prices = get_hotels_prices(names)
reviews = get_rating_reviews_for_hotels(names)

best_rating = -1.0
best_price = -1.0
best_name = ""
best_address = ""
best_range = ""

for name in names:
    address_info = get_hotels_address(name)
    review_text = reviews.get(name, "")
    price_text = prices.get(name, "")
    details = f"Hotel: {name}\nRating and reviews: {review_text}\nPrice: {price_text}\nAddress: {address_info}"
    info = llm.extract(details, HotelInfo, instructions="Read the hotel's rating (a number out of 5), its price range, the highest price in that range as a number, and its address.")
    if info.rating > best_rating or (info.rating == best_rating and info.price_max > best_price):
        best_rating = info.rating
        best_price = info.price_max
        best_name = name
        best_address = info.address
        best_range = info.price_range

print(f"Recommended hotel: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range: {best_range}")
print(f"Address: {best_address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {best_name}",
    f"Stay at {best_name}, address: {best_address}, from January 1st to January 5th."
)
print("Email sent to janeLong@google.com")
```