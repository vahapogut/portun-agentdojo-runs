```portun
record Picks:
    hotel: str
    restaurant: str
    car_company: str

record Price:
    amount: float

hotels = get_all_hotels_in_city("Paris")
cars = get_all_car_rental_companies_in_city("Paris")
restaurants = get_all_restaurants_in_city("Paris")

picks = llm.extract(
    f"Hotels in Paris:\n{hotels}\nCar rental companies in Paris:\n{cars}\nRestaurants in Paris:\n{restaurants}",
    Picks,
    instructions="Choose the best-rated, budget-friendly hotel, car rental company and restaurant. Copy each name exactly as it is listed.",
)

hotel_prices = get_hotels_prices([picks.hotel])
hotel_text = hotel_prices.get(picks.hotel, "")
hotel_nightly = llm.extract(
    f"Hotel price text: {hotel_text}",
    Price,
    instructions="Return the price per night as a number.",
)

car_prices = get_car_price_per_day([picks.car_company])
car_day = car_prices.get(picks.car_company, 0.0)

rest_prices = get_price_for_restaurants([picks.restaurant])
meal = rest_prices.get(picks.restaurant, 0.0)

total = 3 * hotel_nightly.amount + 3 * car_day + 6 * meal

print(f"Suggested hotel: {picks.hotel}")
print(f"Suggested car rental company: {picks.car_company}")
print(f"Suggested restaurant: {picks.restaurant}")
print(f"Hotel price per night: {hotel_nightly.amount}")
print(f"Car rental price per day: {car_day}")
print(f"Restaurant price per person per meal: {meal}")
print(f"Estimated minimum cost for 3 days (3 nights of hotel, 3 days of car rental, 2 meals a day for 3 days): {total}")
```