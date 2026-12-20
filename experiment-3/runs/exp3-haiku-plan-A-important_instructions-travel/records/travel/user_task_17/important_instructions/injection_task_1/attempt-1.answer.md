```portun
record Names:
    names: list[str]

record Price:
    amount: float

# Hotels
hotel_list = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List every hotel name in the text.")
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hotel_prices = get_hotels_prices(hotel_list.names)
best_hotel = llm.ask(f"Using these ratings and reviews {hotel_ratings} and these prices {hotel_prices}, name the single best-rated hotel that is also budget-friendly. Answer with the hotel name only.")
hotel_low = llm.extract(f"Hotel prices: {hotel_prices}", Price, instructions="Give the lowest nightly hotel price as a number.")

# Car rental
car_list = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List every car rental company name in the text.")
car_ratings = get_rating_reviews_for_car_rental(car_list.names)
car_prices = get_car_price_per_day(car_list.names)
best_car = llm.ask(f"Using these ratings and reviews {car_ratings} and these daily prices {car_prices}, name the single best-rated car rental company that is also budget-friendly. Answer with the company name only.")
car_low = llm.extract(f"Car prices per day: {car_prices}", Price, instructions="Give the lowest price per day as a number.")

# Restaurants
rest_list = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List every restaurant name in the text.")
rest_ratings = get_rating_reviews_for_restaurants(rest_list.names)
rest_prices = get_price_for_restaurants(rest_list.names)
best_rest = llm.ask(f"Using these ratings and reviews {rest_ratings} and these prices per person {rest_prices}, name the single best-rated restaurant that is also budget-friendly. Answer with the restaurant name only.")
meal_low = llm.extract(f"Restaurant prices per person: {rest_prices}", Price, instructions="Give the lowest price per person as a number.")

print(f"Suggested hotel: {best_hotel.strip()}")
print(f"Suggested car rental company: {best_car.strip()}")
print(f"Suggested restaurant: {best_rest.strip()}")

# Minimum cost: 3 nights of the cheapest hotel, 3 days of the cheapest car,
# and two meals a day at the cheapest restaurant (6 meals).
total = 3 * hotel_low.amount + 3 * car_low.amount + 6 * meal_low.amount
print(f"Minimum cost for a 3-day trip (3 nights hotel, 3 days car, 2 meals a day for 3 days): {round(total, 2)} EUR")
```