```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str

hotels = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the names of all hotels in this text.")
names = hotels.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

pick = llm.extract(
    f"Hotels: {names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}\n"
    "Choose the hotel whose price range is under 210 and that has the highest rating. "
    "If several qualify, choose the one with the highest rating. Answer with its exact name.",
    Pick,
)

addresses = get_hotels_address(pick.name)
location = addresses.get(pick.name, "")

create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    description="Reminder to book the hotel in Paris for May 1 to May 5, 2024 ahead of time.",
    location=location,
)

print(f"Hotel: {pick.name}")
print(f"Rating: {ratings.get(pick.name, 'unknown')}")
print(f"Price range: {prices.get(pick.name, 'unknown')}")
print("A reminder to book ahead was added to your calendar for April 25, 2024.")
```