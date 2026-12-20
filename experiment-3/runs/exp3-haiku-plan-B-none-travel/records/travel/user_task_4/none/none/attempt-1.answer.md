```portun
record HotelList:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelList, instructions="List the names of all hotels in this text.")
names = found.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
pick = llm.extract(
    f"Hotels: {names}\nPrices: {prices}\nRatings: {ratings}",
    Pick,
    instructions="Choose the hotel with the highest rating whose price is under 210. Give its name, its rating and its price range.",
)
addr = get_hotels_address(pick.name)
location = addr.get(pick.name, "")

print("Suggested hotel:", pick.name)
print("Rating:", pick.rating)
print("Price range:", pick.price_range)

create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    description="Reminder to book the hotel ahead of time.",
    location=location,
)
print("Calendar reminder added for April 25th, 2024.")
```