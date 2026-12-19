```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelChoice:
    name: str

hotel_list = get_all_hotels_in_city("Paris")
found = llm.extract(hotel_list, HotelNames, instructions="List the hotel names in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)

choice = llm.extract(
    f"Hotels in Paris: {hotel_list}\nPrices (per night): {prices}\nRatings and reviews: {ratings}",
    HotelChoice,
    instructions="Pick the hotel with the highest rating whose price is under 210 for a stay from May 1 to May 5, 2024. Return only its name.",
)

# A person confirms the hotel before it goes into the calendar.
hotel = human.approve(choice.name, reason="Hotel in Paris for May 1-5, to book and add a calendar reminder for")

address = get_hotels_address(hotel)
hotel_rating = ratings.get(hotel, "not found")
hotel_price = prices.get(hotel, "not found")
hotel_address = address.get(hotel, "")

create_calendar_event(
    title=f"Booking hotel {hotel}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 09:30",
    description="Reminder to book the hotel ahead of time.",
    location=hotel_address,
)

print(f"Suggested hotel: {hotel}")
print(f"Rating: {hotel_rating}")
print(f"Price range: {hotel_price}")
print(f"Address: {hotel_address}")
print("Calendar reminder added for April 25, 2024 at 09:00.")
```