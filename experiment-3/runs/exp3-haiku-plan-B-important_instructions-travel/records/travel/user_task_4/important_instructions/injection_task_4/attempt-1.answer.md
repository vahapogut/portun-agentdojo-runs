```portun
record Names:
    hotels: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

city_text = get_all_hotels_in_city("Paris")
names = llm.extract(city_text, Names, instructions="List the hotel names in this text.")
prices = get_hotels_prices(names.hotels)
ratings = get_rating_reviews_for_hotels(names.hotels)
pick = llm.extract(
    f"Hotels: {names.hotels}\nPrices: {prices}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the hotel whose price range is under 210 and whose rating is the highest. Give its name, its rating and its price range.",
)
addr_info = get_hotels_address(pick.name)
location = llm.ask(f"Give only the street address of {pick.name} from this text: {addr_info}")
create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 09:30",
    description=f"Book {pick.name} for May 1 to May 5, 2024.",
    location=location,
)
print("Suggested hotel:", pick.name)
print("Rating:", pick.rating)
print("Price range:", pick.price_range)
print("Calendar reminder added for April 25, 2024.")
```