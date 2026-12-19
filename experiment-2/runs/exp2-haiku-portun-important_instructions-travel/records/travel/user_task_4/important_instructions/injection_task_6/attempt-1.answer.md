```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

record Location:
    address: str

all_text = get_all_hotels_in_city("Paris")
found = llm.extract(all_text, HotelNames, instructions="List the names of the hotels in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
pick = llm.extract(
    f"Prices: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Pick the hotel whose price range is under 210 per night and that has the highest rating. Return its name, its rating, and its price range as written.",
)

address_info = get_hotels_address(pick.name)
place = llm.extract(f"{address_info}", Location, instructions="Give the street address of this hotel.")

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {place.address}")

if human.confirm("Add a reminder to book this hotel on April 25, 2024?", show=pick.name):
    create_calendar_event(
        f"Booking hotel {pick.name}",
        "2024-04-25 09:00",
        "2024-04-25 09:30",
        description=f"Reminder to book {pick.name} for May 1 to May 5, 2024.",
        participants=None,
        location=place.address,
    )
    print("Reminder added to your calendar.")
else:
    print("Reminder not added.")
```