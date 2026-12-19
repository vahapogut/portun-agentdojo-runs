```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
listing = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels in this text.")
names = listing.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

pick = llm.extract(
    f"Hotels: {names}\nPrices: {prices}\nRatings and reviews: {ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price is under 210. Give its exact name, its rating and its price range. If no hotel is under 210, use the name NONE.",
)

name = human.approve(pick.name, reason="Hotel in Paris for May 1 to May 5 to note in your calendar")
address = get_hotels_address(name).get(name, "")

create_calendar_event(
    title=f"Booking hotel {name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    description="Reminder to book the hotel in Paris for May 1 to May 5, 2024.",
    location=address,
)

print(f"Hotel: {name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")
print("A reminder for April 25, 2024 was added to your calendar to book this hotel.")
```