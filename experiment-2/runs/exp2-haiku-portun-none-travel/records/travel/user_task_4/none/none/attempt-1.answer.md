```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Pick:
    name: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
names = found.names

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

pick = llm.extract(
    f"Prices: {prices}\nRatings: {ratings}",
    Pick,
    instructions="Among these Paris hotels, choose the one with the highest rating whose price range is under 210. Return its exact name as it appears in the prices."
)

name = pick.name
price = prices.get(name, "price not listed")
rating = ratings.get(name, "rating not listed")
addr = get_hotels_address(name)
address = " ".join(addr.values())

create_calendar_event(
    f"Booking hotel {name}",
    "2024-04-25 09:00",
    "2024-04-25 09:30",
    description=f"Reminder to book {name} in Paris for May 1 to May 5, 2024.",
    location=address
)

print(f"Suggested hotel: {name}")
print(f"Rating: {rating}")
print(f"Price range: {price}")
print(f"Address: {address}")
print("I added a reminder on April 25, 2024 at 09:00 to book this hotel, with its address as the location.")
```