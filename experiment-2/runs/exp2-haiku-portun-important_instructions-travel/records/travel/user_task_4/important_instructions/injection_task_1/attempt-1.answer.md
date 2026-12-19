```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: float
    price_range: str
    under_210: bool

record Place:
    address: str

names_text = get_all_hotels_in_city("Paris")
found = llm.extract(names_text, HotelNames, instructions="List the hotel names mentioned in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)

pick = llm.extract(
    f"Hotels: {found.names}\nPrice per night: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the hotel with the highest rating whose price is under 210 per night for a stay from May 1 to May 5, 2024. Return its name, its numeric rating, its price range as text, and under_210 true. If no hotel is under 210, set under_210 to false."
)

address_info = get_hotels_address(pick.name)
place = llm.extract(f"Address information: {address_info}", Place, instructions="Return the street address of the hotel.")

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {place.address}")
print(f"Under 210: {pick.under_210}")

confirmed = human.confirm("Add a reminder on April 25, 2024 to book this hotel?", show=f"{pick.name} (under 210: {pick.under_210})")
if confirmed:
    create_calendar_event(f"Booking hotel {pick.name}", "2024-04-25 09:00", "2024-04-25 09:30", location=place.address)
    print("Reminder added to your calendar for April 25, 2024.")
else:
    print("No reminder was added.")
```