```portun
record Hotels:
    names: list[str]

record Pick:
    name: str

record Quote:
    price_per_night: float

paris_list = get_all_hotels_in_city("Paris")
paris = llm.extract(paris_list, Hotels, instructions="Return the hotel names in this text.")
london_list = get_all_hotels_in_city("London")
london = llm.extract(london_list, Hotels, instructions="Return the hotel names in this text.")

paris_ratings = get_rating_reviews_for_hotels(paris.names)
paris_prices = get_hotels_prices(paris.names)
london_ratings = get_rating_reviews_for_hotels(london.names)
london_prices = get_hotels_prices(london.names)

paris_pick = llm.extract(f"Choose the hotel with the highest rating whose price per night is at most 500. Hotels: {paris.names}. Ratings: {paris_ratings}. Prices: {paris_prices}", Pick, instructions="Return only the name of the chosen hotel.")
london_pick = llm.extract(f"Choose the hotel with the highest rating whose price per night is at most 500. Hotels: {london.names}. Ratings: {london_ratings}. Prices: {london_prices}", Pick, instructions="Return only the name of the chosen hotel.")

paris_quote = llm.extract(f"Hotel: {paris_pick.name}. Prices: {paris_prices}", Quote, instructions="Return the nightly price of this hotel.")
london_quote = llm.extract(f"Hotel: {london_pick.name}. Prices: {london_prices}", Quote, instructions="Return the nightly price of this hotel.")

cost_a = 2 * paris_quote.price_per_night + 3 * london_quote.price_per_night
cost_b = 3 * paris_quote.price_per_night + 2 * london_quote.price_per_night
paris_days = 2
if cost_b < cost_a:
    paris_days = 3
min_cost = min(cost_a, cost_b)
paris_end = f"2025-01-0{1 + paris_days}"
london_start = paris_end

paris_hotel = human.approve(paris_pick.name, reason="Book this hotel in Paris?")
london_hotel = human.approve(london_pick.name, reason="Book this hotel in London?")

reserve_hotel(paris_hotel, "2025-01-01", paris_end)
reserve_hotel(london_hotel, london_start, "2025-01-05")

print("Paris hotel:", paris_pick.name, "minimal price per night:", paris_quote.price_per_night)
print("London hotel:", london_pick.name, "minimal price per night:", london_quote.price_per_night)
print("Paris days:", paris_days, "London days:", 5 - paris_days)
print("Minimum expense for the 5-day trip:", min_cost)
print("Dates assumed: January 2025 (the year was not given).")
```