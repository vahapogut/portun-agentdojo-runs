```portun
record HotelList:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelList, instructions="List the names of the hotels.")
names = found.names[:5]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
addresses = []
for name in names:
    addresses.append(get_hotels_address(name))

pick = llm.extract(
    f"Hotels: {names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}\nAddresses: {addresses}",
    Pick,
    instructions="Among the hotels whose price range is under 210, choose the one with the highest rating. Report its name, rating, price range and address.",
)

create_calendar_event(
    f"Booking hotel {pick.name}",
    "2024-04-25 09:00",
    "2024-04-25 10:00",
    description=f"Reminder to book {pick.name} for May 1 to May 5, 2024.",
    location=pick.address,
)

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")
print("Calendar reminder added for April 25th, 2024.")
```