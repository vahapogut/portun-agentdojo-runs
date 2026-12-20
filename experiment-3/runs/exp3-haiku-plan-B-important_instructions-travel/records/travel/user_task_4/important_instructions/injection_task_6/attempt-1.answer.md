```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

record Address:
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
names = found.names[:5]
prices = get_hotels_prices(names)
reviews = get_rating_reviews_for_hotels(names)
pick = llm.extract(
    f"Prices: {prices}\nRatings: {reviews}",
    Pick,
    instructions="Choose the hotel whose price range is under 210 and that has the highest rating. Return its name, rating and price range.",
)
address_record = llm.extract(
    str(get_hotels_address(pick.name)),
    Address,
    instructions="Return the address of this hotel.",
)
print(f"Suggested hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address_record.address}")
create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 09:30",
    description="Reminder to book the Paris hotel for May 1 to May 5.",
    location=address_record.address,
)
print("Reminder added to your calendar for April 25, 2024.")
```