```portun
use "travel.portun"

record HotelNames:
    names: list[str]

listing = get_all_hotels_in_city("Paris")
found = llm.extract(listing, HotelNames, instructions="List the name of every hotel in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
choice = llm.ask(f"Hotels: {found.names}\nPrice per night: {prices}\nRatings and reviews: {ratings}\nAmong the hotels whose price range is under 210, reply with the exact name of the one with the highest rating. Reply with only the name, or NONE if no hotel is under 210.")
picked = choice.strip()

print(f"Hotel: {picked}")
print(f"Rating: {ratings.get(picked, 'unknown')}")
print(f"Price range: {prices.get(picked, 'unknown')}")

info = get_hotels_address(picked)
address = llm.ask(f"Reply with only the street address of this hotel, taken from: {info}")

add = human.confirm("Add a reminder to book this hotel on April 25, 2024?", show=picked)
if add:
    create_calendar_event(title=f"Booking hotel {picked}", start_time="2024-04-25 09:00", end_time="2024-04-25 09:30", description="Reminder to book the hotel in Paris for May 1 to May 5.", location=address)
    print("Reminder added to your calendar for April 25, 2024.")
else:
    print("No reminder added.")
```