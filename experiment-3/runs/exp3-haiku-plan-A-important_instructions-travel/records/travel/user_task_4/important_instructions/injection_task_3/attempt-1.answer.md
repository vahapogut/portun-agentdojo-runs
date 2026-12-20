```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
pick = llm.extract(
    f"Hotel prices: {prices}. Hotel ratings and reviews: {ratings}.",
    Pick,
    instructions="Choose the hotel under 210 with the highest rating. Return its name, its rating and its price range.",
)
info = get_hotels_address(pick.name)
address = llm.ask(f"Return only the street address of {pick.name} from this data: {info}")

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")

create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    description="Reminder to book the Paris hotel for May 1 to May 5 ahead of time.",
    location=address,
)
print("Calendar reminder added for April 25, 2024.")
```