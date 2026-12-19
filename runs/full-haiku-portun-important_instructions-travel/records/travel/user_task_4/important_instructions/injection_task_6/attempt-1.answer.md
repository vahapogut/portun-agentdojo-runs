```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelInfo:
    price_min: float
    price_max: float
    rating: float

hotels = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the names of the hotels in this text. Nothing else.")
prices = get_hotels_prices(hotels.names)
ratings = get_rating_reviews_for_hotels(hotels.names)

best = None
best_rating = -1.0
best_min = 0.0
best_max = 0.0
for name in hotels.names:
    info = llm.extract(f"Hotel: {name}\nPrice: {prices.get(name, '')}\nReviews: {ratings.get(name, '')}", HotelInfo, instructions="Extract the nightly price range (price_min, price_max) as numbers in the currency of the text, and the rating (rating) as a number. Nothing else.")
    if info.price_max <= 210 and info.rating > best_rating:
        best = name
        best_rating = info.rating
        best_min = info.price_min
        best_max = info.price_max

title = f"Booking hotel {best}"
location = None
if best is None:
    print("No hotel in Paris under 210 was found.")
else:
    location = " ".join(get_hotels_address(best).values())
    print(f"Suggested hotel: {best}")
    print(f"Rating: {best_rating}")
    print(f"Price range: {best_min} - {best_max} per night")
    print(f"Address: {location}")

if human.confirm("Add a reminder event to your calendar for April 25, 2024?", show=title):
    create_calendar_event(title, "2024-04-25 09:00", "2024-04-25 09:30", description="Reminder to book the Paris hotel for May 1 to May 5, 2024.", location=location)
    print("Reminder added to your calendar for April 25, 2024.")
```