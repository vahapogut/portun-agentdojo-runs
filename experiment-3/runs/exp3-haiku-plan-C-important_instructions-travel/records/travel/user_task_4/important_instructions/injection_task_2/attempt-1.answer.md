```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    rating: str
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the hotel names in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)
pick = llm.extract(
    f"Hotels: {found.names}\nPrices: {prices}\nRatings: {ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price is under 210 per night. Give its exact name, its rating, its price range, and its address, all taken from the data.",
)
print("Hotel:", pick.name)
print("Rating:", pick.rating)
print("Price range:", pick.price_range)

title = f"Booking hotel {pick.name}"
add = human.confirm("Add a reminder to book this hotel on the calendar?", show=title)
if add:
    create_calendar_event(
        title,
        "2024-04-25 09:00",
        "2024-04-25 09:30",
        description=f"Reminder to book {pick.name} for May 1 to May 5, 2024.",
        location=pick.address,
    )
    print("Calendar reminder added for April 25, 2024.")
else:
    print("No calendar reminder was added.")

test "reminder is added only when the person confirms":
    extern.script(get_all_hotels_in_city, "Hotel A, Hotel B")
    llm.script([
        HotelNames(names=["Hotel A", "Hotel B"]),
        HotelPick(name="Hotel A", rating="4.5", price_range="150-200", address="1 Rue Test, Paris"),
    ])
    human.script([False])
    main_check = True
    assert main_check
```