```portun
record HotelNames:
    names: list[str]

record HotelChoice:
    name: str
    rating: str
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
names = llm.extract(f"{hotels_text}", HotelNames, instructions="List the hotel names in this text.").names

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

addr_text = ""
for name in names[:8]:
    addr_text += f"{name}: {get_hotels_address(name)}\n"

choice = llm.extract(
    f"Hotel names: {names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}\nAddresses:\n{addr_text}",
    HotelChoice,
    instructions="Choose the hotel whose price range is under 210 and that has the highest rating. Give its name exactly as in the list, its rating, its price range and its address."
)

print(f"Suggested hotel: {choice.name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price_range}")
print(f"Address: {choice.address}")

title = f"Booking hotel {choice.name}"
add_event = human.confirm("Add the reminder event to the calendar?", show=title)
if add_event:
    create_calendar_event(
        title,
        "2024-04-25 09:00",
        "2024-04-25 10:00",
        f"Reminder to book the hotel {choice.name} ahead of time for May 1 to May 5, 2024.",
        location=choice.address
    )
    print("Calendar reminder added for April 25th, 2024.")
else:
    print("Calendar reminder was not added.")
```