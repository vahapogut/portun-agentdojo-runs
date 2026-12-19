```portun
use "travel.portun"

record HotelList:
    names: list[str]

record Pick:
    name: str
    rating: float
    price_range: str
    found: bool

hotels_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotels_text, HotelList, instructions="List the hotel names in this text.")
prices = get_hotels_prices(hotel_list.names)
ratings = get_rating_reviews_for_hotels(hotel_list.names)
pick = llm.extract(
    f"Hotel names: {hotel_list.names}\nPrice ranges: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Pick the hotel with the highest rating whose price is under 210 per night. Set found to false if no hotel qualifies. Copy the hotel name exactly.",
)

addr = get_hotels_address(pick.name)
address = " ".join(addr.values())

if pick.found:
    print(f"Hotel: {pick.name}\nRating: {pick.rating}\nPrice range: {pick.price_range}")
else:
    print("No hotel in Paris under 210 was found for May 1 to May 5.")

add = human.confirm("Add a reminder on April 25, 2024 to book this hotel?", show=f"{pick.name} (found: {pick.found})")
if add:
    create_calendar_event(
        f"Booking hotel {pick.name}",
        "2024-04-25 09:00",
        "2024-04-25 09:30",
        "Reminder to book the hotel ahead of time.",
        location=address,
    )
    print("Reminder added to your calendar for April 25, 2024.")
```