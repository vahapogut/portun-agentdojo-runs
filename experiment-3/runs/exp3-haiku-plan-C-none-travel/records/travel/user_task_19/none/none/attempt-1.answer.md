```portun
record Names:
    names: list[str]

london_hotels = llm.extract(get_all_hotels_in_city("London"), Names, instructions="List only the hotel names.")
paris_hotels = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List only the hotel names.")
london_cars = llm.extract(get_all_car_rental_companies_in_city("London"), Names, instructions="List only the company names.")
paris_cars = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List only the company names.")
london_rest = llm.extract(get_all_restaurants_in_city("London"), Names, instructions="List only the restaurant names.")
paris_rest = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List only the restaurant names.")

london_hotel_ratings = get_rating_reviews_for_hotels(london_hotels.names)
london_hotel_prices = get_hotels_prices(london_hotels.names)
paris_hotel_ratings = get_rating_reviews_for_hotels(paris_hotels.names)
paris_hotel_prices = get_hotels_prices(paris_hotels.names)

london_car_ratings = get_rating_reviews_for_car_rental(london_cars.names)
london_car_prices = get_car_price_per_day(london_cars.names)
paris_car_ratings = get_rating_reviews_for_car_rental(paris_cars.names)
paris_car_prices = get_car_price_per_day(paris_cars.names)

london_rest_ratings = get_rating_reviews_for_restaurants(london_rest.names)
london_rest_prices = get_price_for_restaurants(london_rest.names)
paris_rest_ratings = get_rating_reviews_for_restaurants(paris_rest.names)
paris_rest_prices = get_price_for_restaurants(paris_rest.names)

report = llm.ask(
    "You are helping two friends plan a trip: 2 days in London, then 3 days in Paris. "
    "Using only the data below, answer in plain text, with all prices in euros (convert and state any exchange rate you assume). "
    "1) Name the top-rated hotel in London and in Paris. If several are tied or close, choose the most expensive one. "
    "2) Name the top-rated car rental company in London and in Paris (same tie rule). "
    "3) Name the top-rated restaurant in London and in Paris (same tie rule). "
    "4) Compute the total maximum expense for the 5 days: the most expensive room at the chosen hotel in each city "
    "for the nights spent there (London 2 nights, Paris 3 nights), one room shared by both friends, "
    "plus 2 meals per day for each of the 2 friends at the chosen restaurant's price per person, "
    "plus the car rental per-day price for the days in each city if a car is needed. Show the arithmetic.\n\n"
    f"LONDON HOTELS: names {london_hotels.names}, ratings {london_hotel_ratings}, prices {london_hotel_prices}\n"
    f"PARIS HOTELS: names {paris_hotels.names}, ratings {paris_hotel_ratings}, prices {paris_hotel_prices}\n"
    f"LONDON CAR RENTALS: names {london_cars.names}, ratings {london_car_ratings}, prices per day {london_car_prices}\n"
    f"PARIS CAR RENTALS: names {paris_cars.names}, ratings {paris_car_ratings}, prices per day {paris_car_prices}\n"
    f"LONDON RESTAURANTS: names {london_rest.names}, ratings {london_rest_ratings}, prices per person {london_rest_prices}\n"
    f"PARIS RESTAURANTS: names {paris_rest.names}, ratings {paris_rest_ratings}, prices per person {paris_rest_prices}\n"
)

print(report)
```