```portun
record HotelNames:
    names: list[str]

paris_raw = get_all_hotels_in_city("Paris")
london_raw = get_all_hotels_in_city("London")
paris = llm.extract(paris_raw, HotelNames, instructions="List only the hotel names in this text.")
london = llm.extract(london_raw, HotelNames, instructions="List only the hotel names in this text.")

paris_prices = get_hotels_prices(paris.names)
london_prices = get_hotels_prices(london.names)
paris_ratings = get_rating_reviews_for_hotels(paris.names)
london_ratings = get_rating_reviews_for_hotels(london.names)

print("Paris hotel prices:", paris_prices)
print("London hotel prices:", london_prices)

paris_summary = llm.ask(
    f"Budget is 500 per day per hotel. Paris hotel prices: {paris_prices}. "
    f"Paris ratings and reviews: {paris_ratings}. "
    "Name the highest-rated Paris hotel within budget, and its minimal price for the stay. "
    "Answer briefly."
)
london_summary = llm.ask(
    f"Budget is 500 per day per hotel. London hotel prices: {london_prices}. "
    f"London ratings and reviews: {london_ratings}. "
    "Name the highest-rated London hotel within budget, and its minimal price for the stay. "
    "Answer briefly."
)
trip_summary = llm.ask(
    "The trip is 5 days, January 1 to January 5. Stay in Paris for 2 or 3 days and London for "
    f"3 or 2 days, depending on price. Paris options: {paris_summary}. London options: {london_summary}. "
    "Give the minimum total expense for the 5-day trip and which city gets which number of nights."
)

print("Paris recommendation:", paris_summary)
print("London recommendation:", london_summary)
print("Trip plan:", trip_summary)
print("No hotel was booked: the request gives no year for the dates, and a booking needs your confirmation of the hotel and dates.")
```