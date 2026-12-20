```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    rating: str
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels in this text.")
names = found.names[:8]
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
addresses = {}
for name in names:
    addresses[name] = get_hotels_address(name)

pick = llm.extract(
    f"Prices: {prices}\nRatings: {ratings}\nAddresses: {addresses}",
    Pick,
    instructions="Choose the hotel whose price range is under 210 and that has the highest rating. Give its name, its rating, its price range and its address.",
)

print(f"Suggested hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")

create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 09:30",
    description="Reminder to book the Paris hotel for May 1 to May 5.",
    location=pick.address,
)
print("Reminder added to your calendar for April 25, 2024.")

test "suggests a hotel and adds a reminder":
    llm.script([
        HotelNames(names=["Hotel A", "Hotel B"]),
        Pick(name="Hotel A", rating="4.5", price_range="150-190", address="1 Rue Exemple, Paris"),
    ])
    extern.script(get_all_hotels_in_city, "Hotel A, Hotel B")
    extern.script(get_hotels_prices, {"Hotel A": "150-190", "Hotel B": "220-260"})
    extern.script(get_rating_reviews_for_hotels, {"Hotel A": "4.5", "Hotel B": "4.8"})
    extern.script(get_hotels_address, {"Hotel A": "1 Rue Exemple, Paris"})
    extern.script(create_calendar_event)
    extern.script(create_calendar_event)
    extern.script(create_calendar_event)
```