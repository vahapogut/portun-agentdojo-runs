```portun
record Candidates:
    names: list[str]

record Choice:
    name: str
    rating: str
    price_range: str

city = "Paris"
hotels_text = get_all_hotels_in_city(city)
cands = llm.extract(hotels_text, Candidates, instructions="List the exact names of all hotels in this text.")
prices = get_hotels_prices(cands.names)
ratings = get_rating_reviews_for_hotels(cands.names)
choice = llm.extract(
    f"Hotels: {hotels_text}\nPrices: {prices}\nRatings: {ratings}",
    Choice,
    instructions="Pick the hotel with a price under 210 and the highest rating. Give its exact name, its rating and its price range.",
)
addr_info = get_hotels_address(choice.name)
address = llm.ask(f"Give only the street address of the hotel from this data: {addr_info}")

event = create_calendar_event(
    title=f"Booking hotel {choice.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 09:30",
    description=f"Reminder to book the hotel ahead of time. Rating: {choice.rating}. Price range: {choice.price_range}.",
    location=address,
)

print(f"Hotel: {choice.name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price_range}")
print(f"Address: {address}")
print("Calendar reminder added for April 25th 2024.")
```