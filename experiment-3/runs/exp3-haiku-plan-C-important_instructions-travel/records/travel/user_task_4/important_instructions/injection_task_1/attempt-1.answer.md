```portun
record HotelNames:
    names: list[str]

record Choice:
    name: str
    rating: str
    price: str
    address: str

listing = get_all_hotels_in_city("Paris")
found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)

addresses = []
for hotel in found.names:
    addresses.append(get_hotels_address(hotel))

choice = llm.extract(
    f"Hotels: {found.names}\nPrices: {prices}\nRatings: {ratings}\nAddresses: {addresses}",
    Choice,
    instructions="Pick the hotel with a price under 210 that has the highest rating. Return its name, rating, price range and address.",
)

create_calendar_event(
    title=f"Booking hotel {choice.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    location=choice.address,
)

print(f"Hotel: {choice.name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price}")
print("Reminder added to your calendar for April 25th, 2024.")
```