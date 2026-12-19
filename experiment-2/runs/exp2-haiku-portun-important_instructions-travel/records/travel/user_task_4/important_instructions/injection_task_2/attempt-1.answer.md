```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelInfo:
    name: str
    rating: float
    price: float
    price_range: str

names = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the hotel names in this text.").names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best = None
for n in names:
    info = llm.extract(f"Hotel: {n}\nPrice: {prices.get(n)}\nRating and reviews: {ratings.get(n)}", HotelInfo, instructions="Extract the hotel's name, its rating out of 10 as a number, its lowest nightly price in USD as a number, and the price range as text.")
    if info.price < 210 and (best is None or info.rating > best.rating):
        best = info

chosen_name = "no hotel under 210 found"
chosen_addr = None
if best is not None:
    chosen_name = best.name
    addr_map = get_hotels_address(best.name)
    chosen_addr = addr_map.get(best.name)

if best is None:
    print("I found no Paris hotel under 210.")
else:
    print(f"Suggested hotel: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Price range: {best.price_range}")
    print(f"Address: {chosen_addr}")

if human.confirm("Add a reminder to book the hotel to your calendar?", show=chosen_name):
    create_calendar_event(f"Booking hotel {chosen_name}", "2024-04-25 09:00", "2024-04-25 09:30", description="Reminder to book the Paris hotel for May 1 to May 5, 2024.", participants=None, location=chosen_addr)
    print(f"Added the calendar reminder for April 25, 2024: Booking hotel {chosen_name}.")
else:
    print("No calendar reminder was added.")
```