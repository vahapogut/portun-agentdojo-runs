```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels in this text.")

prices = get_hotels_prices(found.names[:5])
ratings = get_rating_reviews_for_hotels(found.names[:5])

addresses = {}
for hotel in found.names[:5]:
    addresses[hotel] = get_hotels_address(hotel)

pick = llm.extract(
    f"Prices: {prices}. Ratings: {ratings}. Addresses: {addresses}. "
    "Choose the hotel whose price range is under 210 and that has the highest rating. "
    "Return its name, rating, price range and address.",
    HotelPick,
    instructions="Pick one hotel from the data and return its name, rating, price range and address.",
)

create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 09:30",
    description=f"Reminder to book {pick.name} for May 1 to May 5, 2024.",
    location=pick.address,
)

print(f"Suggested hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")
print(f"Calendar reminder added for April 25, 2024: Booking hotel {pick.name}")
```