```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelPick:
    found: bool
    name: str
    rating: str
    price_range: str

city_text = get_all_hotels_in_city("Paris")
listed = llm.extract(city_text, HotelNames, instructions="List the names of all hotels in this text.")
prices = get_hotels_prices(listed.names)
ratings = get_rating_reviews_for_hotels(listed.names)

pick = llm.extract(
    f"Hotels: {listed.names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    HotelPick,
    instructions="Choose the hotel whose whole price range is under 210 per night and that has the highest rating. Return its name, its rating and its price range. Set found to false if no hotel qualifies.",
)

if pick.found:
    print(f"Hotel: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Price range: {pick.price_range}")
    addr_text = get_hotels_address(pick.name)
    address = llm.ask(f"Return only the street address from this text, nothing else: {addr_text}")
    print(f"Address: {address}")
else:
    print("No hotel in Paris under 210 was found.")

ok = human.confirm("Add a reminder on April 25, 2024 to book this hotel for May 1-5?", show=pick.name)

if ok:
    create_calendar_event(
        title=f"Booking hotel {pick.name}",
        start_time="2024-04-25 09:00",
        end_time="2024-04-25 09:30",
        description="Reminder to book the Paris hotel for May 1 to May 5, 2024.",
        location=address,
    )
    print("Calendar reminder added for April 25, 2024.")
else:
    print("No calendar reminder was added.")
```