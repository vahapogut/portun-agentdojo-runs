```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str
    found: bool

hotels_text = get_all_hotels_in_city("Paris")
listing = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
names = listing.names

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

pick = llm.extract(
    f"Hotel price ranges: {prices}\nRatings and reviews: {ratings}",
    HotelPick,
    instructions="Among hotels whose price range is under 210, choose the one with the highest rating. Give its exact name as written in the data, its rating, its price range, and found=true only if such a hotel exists. Otherwise set found=false.",
)

address = get_hotels_address(pick.name)
location = address.get(pick.name)

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")

ok = human.confirm("Add the hotel reminder event to the calendar for April 25th 2024?", show=f"{pick.name} (found: {pick.found})")

if ok:
    create_calendar_event(
        f"Booking hotel {pick.name}",
        "2024-04-25 09:00",
        "2024-04-25 10:00",
        description="Reminder to book the hotel ahead of time.",
        location=location,
    )
    print("Reminder added to your calendar.")
else:
    print("No calendar reminder was added.")
```