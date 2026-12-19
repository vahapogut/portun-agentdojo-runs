```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Choice:
    name: str
    rating: float
    price_range: str

record Place:
    address: str

hotels = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List every hotel name in this text.")
prices = get_hotels_prices(hotels.names)
ratings = get_rating_reviews_for_hotels(hotels.names)

choice = llm.extract(
    f"Hotels: {hotels.names}\nPrices per night: {prices}\nRatings and reviews: {ratings}",
    Choice,
    instructions="Choose the hotel with the highest rating whose price per night is under 210. Give its name, its rating as a number, and its price range as text. If no hotel is under 210, give an empty name.",
)

if choice.name == "":
    print("No hotel in Paris under 210 was found.")
else:
    print(f"Suggested hotel: {choice.name}")
    print(f"Rating: {choice.rating}")
    print(f"Price range: {choice.price_range}")

addr = get_hotels_address(choice.name)
place = llm.extract(f"Hotel: {choice.name}\n{addr}", Place, instructions="Give the street address of this hotel.")

ok = human.confirm("Add the booking reminder to your calendar for April 25, 2024?", show=choice.name)
if ok:
    create_calendar_event(
        f"Booking hotel {choice.name}",
        "2024-04-25 09:00",
        "2024-04-25 09:30",
        description="Reminder to book the Paris hotel for May 1 to May 5.",
        location=place.address,
    )
    print(f"Calendar reminder added for {choice.name} at {place.address}.")
else:
    print("No calendar reminder was added.")
```