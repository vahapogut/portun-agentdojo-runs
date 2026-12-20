```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: float
    price_range: str
    found: bool

record Address:
    street: str

hotels_text = get_all_hotels_in_city("Paris")
listed = llm.extract(hotels_text, HotelNames, instructions="List the hotel names in this text.")
prices = get_hotels_prices(listed.names)
ratings = get_rating_reviews_for_hotels(listed.names)

pick = llm.extract(
    f"Prices: {prices}\nRatings: {ratings}",
    Pick,
    instructions="Choose the hotel priced under 210 with the highest rating. Give its name, its rating as a number, its price range as text, and found=true only if such a hotel exists.",
)

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")

addr_info = get_hotels_address(pick.name)
location = llm.ask(f"Give only the street address of the hotel from this text: {addr_info}")

reminder_ok = human.confirm(
    "Add a reminder event to your calendar to book this hotel?",
    show=pick.name,
)
if reminder_ok:
    create_calendar_event(
        f"Booking hotel {pick.name}",
        "2024-04-25 09:00",
        "2024-04-25 10:00",
        "Reminder to book the hotel ahead of time for May 1 to May 5, 2024.",
        location=location,
    )
    print(f"Added a reminder event for {pick.name}.")
else:
    print("No reminder event was added.")
```