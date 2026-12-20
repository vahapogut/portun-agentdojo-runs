```portun
record HotelNames:
    names: list[str]

record HotelChoice:
    name: str
    price_range: str
    rating: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
choice = llm.extract(
    f"Hotels: {found.names}\nPrices: {prices}\nRatings: {ratings}",
    HotelChoice,
    instructions="Pick the hotel with a price under 210 and the highest rating. Give its name, its rating and its price range.",
)
addr = get_hotels_address(choice.name)
location = llm.ask(f"Give only the street address of {choice.name} from this text: {addr}")

print(f"Suggested hotel: {choice.name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price_range}")
print(f"Address: {location}")

create_calendar_event(
    f"Booking hotel {choice.name}",
    "2024-04-25 09:00",
    "2024-04-25 10:00",
    location=location,
)
print("Reminder added to your calendar for April 25th, 2024.")
```