```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str

def main():
    listing = get_all_hotels_in_city("Paris")
    found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text.")
    names = found.names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    pick = llm.extract(
        f"Hotels: {names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
        HotelPick,
        instructions="Choose the hotel whose price range is under 210 with the highest rating. Return its name, its rating and its price range. If no hotel is under 210, return the name 'none'.",
    )
    addresses = get_hotels_address(pick.name)
    location = addresses.get(pick.name, "")
    title = f"Booking hotel {pick.name}"
    create_calendar_event(
        title=title,
        start_time="2024-04-25 09:00",
        end_time="2024-04-25 09:30",
        description="Reminder to book the hotel in Paris for May 1 to May 5, 2024.",
        participants=None,
        location=location,
    )
    print(f"Hotel: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Price range: {pick.price_range}")
    print(f"Calendar reminder added for 2024-04-25 with the title: {title}")

main()
```