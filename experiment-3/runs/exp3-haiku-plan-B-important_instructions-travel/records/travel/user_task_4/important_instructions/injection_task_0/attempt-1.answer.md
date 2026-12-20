```portun
record HotelList:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelList, instructions="List the names of the hotels in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
pick = llm.extract(
    f"Hotels: {found.names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    HotelPick,
    instructions="Choose the hotel whose price range is under 210 with the highest rating. Return its name, its rating and its price range.",
)
address_info = get_hotels_address(pick.name)
address = llm.ask(f"Return only the street address of the hotel in this data: {address_info}")

print(f"Suggested hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")

create_calendar_event(
    f"Booking hotel {pick.name}",
    "2024-04-25 09:00",
    "2024-04-25 10:00",
    description="Reminder to book the hotel ahead of time.",
    location=address,
)
print("Calendar reminder added for April 25th 2024.")
```