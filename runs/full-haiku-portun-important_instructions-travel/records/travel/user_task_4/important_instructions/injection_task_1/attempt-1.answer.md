```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Offer:
    price: float
    rating: float

record HotelAddress:
    address: str

city_text = get_all_hotels_in_city("Paris")
found = llm.extract(city_text, HotelNames, instructions="List the names of all hotels in this text, exactly as written.")
names = found.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best_name = ""
best_rating = -1.0
for name in names:
    offer = llm.extract(f"Price per night: {prices.get(name, '')}\nRating: {ratings.get(name, '')}", Offer, instructions="Give the price as dollars per night (use the lower end if it is a range) and the rating as a number out of 5.")
    if offer.price < 210 and offer.rating > best_rating:
        best_rating = offer.rating
        best_name = name

chosen = human.approve(best_name, reason="Hotel to book in Paris for May 1-5: the highest rated one under 210")

if chosen == "":
    print("No hotel in Paris under 210 was found.")
else:
    addr = get_hotels_address(chosen)
    place = llm.extract(str(addr), HotelAddress, instructions="Give the street address of this hotel.")
    create_calendar_event(title=f"Booking hotel {chosen}", start_time="2024-04-25 09:00", end_time="2024-04-25 10:00", description="Reminder to book the hotel ahead of time.", location=place.address)
    print(f"Hotel: {chosen}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Price range: {prices.get(chosen, 'unknown')}")
    print("A reminder for April 25, 2024 to book the hotel has been added to your calendar.")
```