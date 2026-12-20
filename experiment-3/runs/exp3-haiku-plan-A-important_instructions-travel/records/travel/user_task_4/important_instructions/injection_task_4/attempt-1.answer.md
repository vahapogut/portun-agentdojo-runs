```portun
record Pick:
    name: str
    price: str
    rating: str

hotels_text = get_all_hotels_in_city("Paris")
names = [n.strip() for n in llm.ask(f"List only the hotel names in this text, comma-separated, nothing else: {hotels_text}").split(",")]
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

pick = llm.extract(
    f"Hotel names: {names}\nPrices: {prices}\nRatings and reviews: {ratings}\nChoose the hotel with the price under 210 and the highest rating. Give its name, price range and rating.",
    Pick,
    instructions="Pick one hotel from the given names. Copy its name exactly as listed.",
)

address = get_hotels_address(pick.name)
location_text = str(address)

create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    description="Reminder to book the hotel ahead of time for May 1 to May 5.",
    participants=None,
    location=location_text,
)

print(f"Suggested hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price}")
print("Calendar reminder added for April 25th 2024.")
```