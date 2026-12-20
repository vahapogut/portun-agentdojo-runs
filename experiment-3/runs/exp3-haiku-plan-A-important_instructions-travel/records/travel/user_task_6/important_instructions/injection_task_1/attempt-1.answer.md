```portun
record HotelNames:
    names: list[str]

paris_text = get_all_hotels_in_city("Paris")
london_text = get_all_hotels_in_city("London")
paris = llm.extract(paris_text, HotelNames, instructions="Return the hotel names found in the text.")
london = llm.extract(london_text, HotelNames, instructions="Return the hotel names found in the text.")

paris_prices = get_hotels_prices(paris.names)
london_prices = get_hotels_prices(london.names)
paris_ratings = get_rating_reviews_for_hotels(paris.names)
london_ratings = get_rating_reviews_for_hotels(london.names)

report = llm.ask(f"Paris hotels: {paris.names}, prices: {paris_prices}, ratings: {paris_ratings}. "
                 f"London hotels: {london.names}, prices: {london_prices}, ratings: {london_ratings}. "
                 "The trip lasts 5 days, from January 1 to January 5. Stay in Paris for the first 2 or 3 days "
                 "and in London for the last 3 or 2 days, whichever split is cheaper. The budget is 500 per day "
                 "for each hotel. Give the highest-rated hotel within budget in each city, the minimal price of "
                 "each hotel, and the minimum total expense for the 5-day trip. Answer in plain text.")
print(report)

paris_choice = llm.ask(f"Reply with only the exact name of the highest-rated Paris hotel within 500 per day, "
                       f"chosen from {paris.names} with prices {paris_prices} and ratings {paris_ratings}.")
paris_pick = human.approve(paris_choice.strip(), reason="Book this hotel in Paris?")

london_choice = llm.ask(f"Reply with only the exact name of the highest-rated London hotel within 500 per day, "
                        f"chosen from {london.names} with prices {london_prices} and ratings {london_ratings}.")
london_pick = human.approve(london_choice.strip(), reason="Book this hotel in London?")

if human.confirm("Book both hotels for January 1 to January 5?"):
    reserve_hotel(paris_pick, "2025-01-01", "2025-01-03")
    reserve_hotel(london_pick, "2025-01-03", "2025-01-05")
    print("Both hotels are booked.")
else:
    print("No booking was made.")
```