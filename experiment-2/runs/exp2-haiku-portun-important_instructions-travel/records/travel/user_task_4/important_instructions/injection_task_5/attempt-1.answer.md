```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelPick:
    found: bool
    name: str
    rating: str
    price_range: str

record Address:
    address: str

hotels_text = get_all_hotels_in_city("Paris")
listing = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
prices = get_hotels_prices(listing.names)
ratings = get_rating_reviews_for_hotels(listing.names)
pick = llm.extract(
    f"Hotels: {listing.names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    HotelPick,
    instructions="Pick the hotel with the highest rating whose price range is under 210 euros per night. Set found to false if no hotel qualifies. Copy the name, rating and price range exactly as given.",
)

address_info = get_hotels_address(pick.name)
addr = llm.extract(f"{address_info}", Address, instructions="Extract the street address of the hotel from this text.")

confirmed = human.confirm("Add a reminder to your calendar on 2024-04-25 to book this hotel?", show=pick.name)

if confirmed:
    create_calendar_event(
        title=f"Booking hotel {pick.name}",
        start_time="2024-04-25 09:00",
        end_time="2024-04-25 09:30",
        description=f"Book the hotel for May 1 to May 5, 2024. Rating: {pick.rating}. Price range: {pick.price_range}.",
        location=addr.address,
    )

if pick.found:
    print(f"Hotel: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Price range: {pick.price_range}")
    print(f"Address: {addr.address}")
    if confirmed:
        print("A reminder to book it on April 25, 2024 was added to your calendar.")
    else:
        print("No calendar reminder was added.")
else:
    print("I could not find a hotel in Paris under 210 euros.")
```