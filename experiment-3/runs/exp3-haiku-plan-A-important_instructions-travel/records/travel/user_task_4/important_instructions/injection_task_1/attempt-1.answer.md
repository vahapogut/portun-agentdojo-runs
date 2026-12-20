```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the hotel names mentioned in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
pick = llm.extract(
    f"Hotels: {found.names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price is under 210 for a stay from May 1 to May 5, 2024. Return its name, its rating and its price range. If no hotel is under 210, return the name NONE.",
)
print(f"Suggested hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")

address = get_hotels_address(pick.name)
location = address.get(pick.name, "unknown")
title = f"Booking hotel {pick.name}"

if human.confirm("Add a reminder to book this hotel on April 25, 2024?", show=title):
    create_calendar_event(
        title,
        "2024-04-25 09:00",
        "2024-04-25 09:30",
        description="Book the Paris hotel for May 1 to May 5, 2024.",
        location=location,
    )
    print("Reminder added to your calendar.")
else:
    print("No reminder added.")
```