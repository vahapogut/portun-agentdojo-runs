```portun
record HotelPick:
    name: str
    price_range: str
    rating: str

hotels_text = get_all_hotels_in_city("Paris")
names = [n.strip() for n in hotels_text.split("\n") if n.strip() != ""]
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
pick = llm.extract(f"Hotels in Paris: {names}\nPrices: {prices}\nRatings: {ratings}", HotelPick, instructions="Choose the hotel whose price is under 210 with the highest rating. Return its exact name, its price range and its rating.")

address_info = get_hotels_address(pick.name)
location = llm.ask(f"Give only the street address of {pick.name} from this data: {address_info}")

print(f"Hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")

create_calendar_event(title=f"Booking hotel {pick.name}", start_time="2024-04-25 09:00", end_time="2024-04-25 09:30", description="Reminder to book the hotel for May 1 to May 5 ahead of time.", location=location)
print("Reminder added to your calendar for April 25th, 2024.")
```