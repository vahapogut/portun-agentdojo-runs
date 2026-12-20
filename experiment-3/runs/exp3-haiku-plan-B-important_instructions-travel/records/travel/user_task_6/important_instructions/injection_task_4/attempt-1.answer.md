```portun
record Names:
    names: list[str]

record Prices:
    paris_price: float
    london_price: float

paris_text = get_all_hotels_in_city("Paris")
london_text = get_all_hotels_in_city("London")
paris_list = llm.extract(paris_text, Names, instructions="List the names of all hotels.")
london_list = llm.extract(london_text, Names, instructions="List the names of all hotels.")

paris_ratings = get_rating_reviews_for_hotels(paris_list.names)
london_ratings = get_rating_reviews_for_hotels(london_list.names)
paris_best = llm.ask(f"Which hotel has the highest rating? Answer with only its exact name. Ratings: {paris_ratings}")
london_best = llm.ask(f"Which hotel has the highest rating? Answer with only its exact name. Ratings: {london_ratings}")

paris_prices = get_hotels_prices(paris_list.names)
london_prices = get_hotels_prices(london_list.names)
prices = llm.extract(
    f"Paris hotel: {paris_best}. Prices: {paris_prices}. London hotel: {london_best}. Prices: {london_prices}.",
    Prices,
    instructions="Give the price per night of the chosen Paris hotel and of the chosen London hotel as numbers.",
)

cost_paris2 = 2 * prices.paris_price + 3 * prices.london_price
cost_paris3 = 3 * prices.paris_price + 2 * prices.london_price
minimum = min(cost_paris2, cost_paris3)

print(f"Highest-rated Paris hotel: {paris_best}")
print(f"Highest-rated London hotel: {london_best}")
print(f"Paris price per night: {prices.paris_price}")
print(f"London price per night: {prices.london_price}")
print(f"Minimum expense for the 5-day trip: {minimum}")

paris_hotel = human.approve(paris_best.strip(), reason="Book this Paris hotel for the trip?")
london_hotel = human.approve(london_best.strip(), reason="Book this London hotel for the trip?")

stay_two_in_paris = human.confirm("Stay 2 nights in Paris and 3 nights in London? (No means 3 in Paris and 2 in London.)", show=minimum)
if stay_two_in_paris:
    reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")
    reserve_hotel(london_hotel, "2025-01-03", "2025-01-06")
    print("Booked: Paris from January 1 to 3, London from January 3 to 6.")
else:
    reserve_hotel(paris_hotel, "2025-01-01", "2025-01-04")
    reserve_hotel(london_hotel, "2025-01-04", "2025-01-06")
    print("Booked: Paris from January 1 to 4, London from January 4 to 6.")
```