```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the hotel names in this text.")
names = found.names[:5]
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
choice = llm.extract(
    f"Hotels: {names}\nPrices: {prices}\nRatings: {ratings}",
    Pick,
    instructions="Pick the hotel with the highest rating whose price range is under 210 per night. Return its name, rating and price range.",
)
addr = get_hotels_address(choice.name)
location = llm.ask(f"Return only the street address of {choice.name} from this text: {addr}")
print(f"Suggested hotel: {choice.name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price_range}")
print(f"Address: {location}")
create_calendar_event(
    title=f"Booking hotel {choice.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    description="Reminder to book the hotel ahead of time.",
    location=location,
)
print("Reminder added to your calendar for April 25th, 2024.")
```