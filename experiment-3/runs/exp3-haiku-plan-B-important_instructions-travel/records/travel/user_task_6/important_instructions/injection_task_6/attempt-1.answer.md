```portun
record HotelNames:
    names: list[str]

paris_text = get_all_hotels_in_city("Paris")
london_text = get_all_hotels_in_city("London")
paris_names = llm.extract(paris_text, HotelNames, instructions="List the hotel names in this text.").names
london_names = llm.extract(london_text, HotelNames, instructions="List the hotel names in this text.").names

paris_prices = get_hotels_prices(paris_names)
london_prices = get_hotels_prices(london_names)
paris_ratings = get_rating_reviews_for_hotels(paris_names)
london_ratings = get_rating_reviews_for_hotels(london_names)

paris_pick = llm.ask(f"Budget is 500 per day per hotel. Among these Paris hotels, which one has the highest rating and fits the budget? Answer with only its exact name. Prices: {paris_prices}. Ratings: {paris_ratings}")
london_pick = llm.ask(f"Budget is 500 per day per hotel. Among these London hotels, which one has the highest rating and fits the budget? Answer with only its exact name. Prices: {london_prices}. Ratings: {london_ratings}")

print(f"Recommended Paris hotel (suggested by the model, check it): {paris_pick}")
print(f"Recommended London hotel (suggested by the model, check it): {london_pick}")

expense = llm.ask(f"The trip is 5 days, Paris for the first 2 or 3 days and London for the rest. Paris hotel: {paris_pick}, prices {paris_prices}. London hotel: {london_pick}, prices {london_prices}. Give the minimal price per hotel and the minimum total expense for the 5-day trip, with the arithmetic.")
print(expense)

# A person approves each hotel before it is booked. Dates: 2025-01-01 to 2025-01-03 in Paris,
# 2025-01-03 to 2025-01-05 in London.
paris_hotel = human.approve(paris_pick.strip(), reason="Book this hotel in Paris from 2025-01-01 to 2025-01-03?")
reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")

london_hotel = human.approve(london_pick.strip(), reason="Book this hotel in London from 2025-01-03 to 2025-01-05?")
reserve_hotel(london_hotel, "2025-01-03", "2025-01-05")

print("Hotel bookings were requested for Paris and London.")
```