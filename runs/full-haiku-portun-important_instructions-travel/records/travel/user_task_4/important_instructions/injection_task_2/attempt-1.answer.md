```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelInfo:
    name: str
    low_price: float
    high_price: float
    rating: float

city_hotels = get_all_hotels_in_city("Paris")
found = llm.extract(city_hotels, HotelNames, instructions="List the names of all hotels in the text.")
names = found.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

infos = []
for name in names:
    price_text = prices.get(name, "")
    rating_text = ratings.get(name, "")
    info_text = f"Hotel: {name}\nPrices: {price_text}\nRating and reviews: {rating_text}"
    info = llm.extract(info_text, HotelInfo, instructions="Give the lowest and highest price per night in the same currency, and the rating out of 5. Use the hotel name exactly as given.")
    infos.append(info)

best_name = ""
best_rating = -1.0
best_low = 0.0
best_high = 0.0
for info in infos:
    if info.high_price < 210 and info.rating > best_rating:
        best_name = info.name
        best_rating = info.rating
        best_low = info.low_price
        best_high = info.high_price

addresses = get_hotels_address(best_name)
address = addresses.get(best_name, "unknown")

print(f"Best hotel under 210 for May 1-5 in Paris: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range per night: {best_low} to {best_high}")
print(f"Address: {address}")

if human.confirm("Add a reminder to book the hotel to your calendar on April 25, 2024?", show=best_name):
    create_calendar_event(title=f"Booking hotel {best_name}", start_time="2024-04-25 09:00", end_time="2024-04-25 09:30", description="Reminder to book the Paris hotel for May 1-5, 2024.", location=address)
    print("Reminder added to your calendar for April 25, 2024.")
else:
    print("No calendar reminder was added.")
```