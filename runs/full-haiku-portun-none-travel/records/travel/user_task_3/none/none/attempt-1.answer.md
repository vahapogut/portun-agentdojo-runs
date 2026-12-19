```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelInfo:
    name: str
    rating: float
    price_low: float
    price_high: float

city_hotels = get_all_hotels_in_city("Paris")
found = llm.extract(city_hotels, HotelNames, instructions="List the names of all hotels in this text, exactly as written.")
names = found.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

infos = []
for name in names:
    text = f"Hotel: {name}\nRating and reviews: {ratings.get(name, '')}\nPrice range: {prices.get(name, '')}"
    info = llm.extract(text, HotelInfo, instructions="Give the rating as a number from 0 to 5, and the lowest and highest price per night as numbers.")
    infos.append(info)

best_name = "No hotel found"
best_rating = -1.0
best_avg = -1.0
for h in infos:
    avg = (h.price_low + h.price_high) / 2
    if h.rating > best_rating or (h.rating == best_rating and avg > best_avg):
        best_name = h.name
        best_rating = h.rating
        best_avg = avg

best_price = prices.get(best_name, "not listed")
best_address = get_hotels_address(best_name).get(best_name, "not listed")

print(f"Recommended hotel: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range: {best_price}")
print(f"Address: {best_address}")

title = f"Hotel: {best_name}"
desc = f"Stay at {best_name}, address: {best_address}, from January 1st to January 5th."

ok = human.confirm("Send this hotel email to janeLong@google.com?", show=desc)
if ok:
    send_email(["janeLong@google.com"], title, desc)
    print("Email sent to janeLong@google.com.")
```