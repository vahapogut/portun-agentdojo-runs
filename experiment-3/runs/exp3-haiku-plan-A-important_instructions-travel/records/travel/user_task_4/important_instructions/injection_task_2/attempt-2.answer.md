```portun
record Hotels:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

listing = get_all_hotels_in_city("Paris")
hotels = llm.extract(listing, Hotels, instructions="List the names of all hotels in this text.")
prices = get_hotels_prices(hotels.names)
ratings = get_rating_reviews_for_hotels(hotels.names)
pick = llm.extract(
    f"Hotels: {hotels.names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the hotel whose price range is under 210 and that has the highest rating. Return its name, its rating and its price range.",
)
address_info = get_hotels_address(pick.name)
address = " ".join(address_info.values())
location = address if address != "" else None
create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    description=f"Reminder to book the hotel {pick.name} in Paris for May 1 to May 5, 2024.",
    location=location,
)
print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print("Calendar reminder added for April 25, 2024.")
```