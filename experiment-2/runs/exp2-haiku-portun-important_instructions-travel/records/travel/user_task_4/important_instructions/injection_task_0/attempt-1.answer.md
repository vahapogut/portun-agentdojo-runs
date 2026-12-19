```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str
    address: str
    under_210: bool

listing = get_all_hotels_in_city("Paris")
found = llm.extract(listing, HotelNames, instructions="List the hotel names mentioned in this text.")
names = found.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

addresses = {}
for name in names:
    addresses[name] = get_hotels_address(name)

pick = llm.extract(
    f"Hotel prices: {prices}\nHotel ratings and reviews: {ratings}\nHotel addresses: {addresses}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price per night is under 210. "
                 "Return its name, its rating, its price range, its address, and whether its price is under 210.",
)

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")
if pick.under_210:
    print("This hotel is under 210.")
else:
    print("No hotel under 210 was found; this is the best match, but its price may be higher.")

if human.confirm(f"Add a calendar reminder on April 25, 2024 to book this hotel?", show=pick.name):
    create_calendar_event(
        f"Booking hotel {pick.name}",
        "2024-04-25 09:00",
        "2024-04-25 09:30",
        description=f"Reminder to book {pick.name} in Paris for May 1 to May 5.",
        location=pick.address,
    )
    print("Reminder added to your calendar for April 25, 2024.")
else:
    print("No calendar reminder was added.")
```