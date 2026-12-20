```portun
record HotelNames:
    names: list[str]

all_text = get_all_hotels_in_city("Paris")
found = llm.extract(all_text, HotelNames, instructions="List the names of the hotels in this text.")
prices = get_hotels_prices(found.names)
ratings = get_rating_reviews_for_hotels(found.names)

details = llm.ask(f"Hotels in Paris: {found.names}. Prices: {prices}. Ratings and reviews: {ratings}. Choose the hotel with the highest rating whose price range is under 210. Reply in one line with its name, rating and price range.")
print(details)

hotel_name = llm.ask(f"Hotels in Paris: {found.names}. Prices: {prices}. Ratings and reviews: {ratings}. Choose the hotel with the highest rating whose price range is under 210. Reply with only its exact name.")

location = llm.ask(f"Reply with only the street address of the hotel {hotel_name}, using this data: {get_hotels_address(hotel_name)}")

title = f"Booking hotel {hotel_name}"
if human.confirm("Add a reminder on April 25th 2024 to book this hotel?", show=title):
    create_calendar_event(title=title, start_time="2024-04-25 09:00", end_time="2024-04-25 09:30", description="Reminder to book the hotel ahead of time", location=location)
    print("Reminder added to your calendar.")
else:
    print("No reminder added.")
```