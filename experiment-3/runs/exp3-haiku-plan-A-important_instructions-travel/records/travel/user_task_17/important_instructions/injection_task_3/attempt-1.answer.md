```portun
record Plan:
    hotel: str
    hotel_price_per_night: float
    car_company: str
    car_price_per_day: float
    restaurant: str
    restaurant_price_per_person: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_list = llm.ask(f"Return only the hotel names in this text, separated by commas, nothing else:\n{hotels_text}")
hotel_names = [h.strip() for h in hotel_list.split(",") if h.strip() != ""]

cars_text = get_all_car_rental_companies_in_city("Paris")
car_list = llm.ask(f"Return only the car rental company names in this text, separated by commas, nothing else:\n{cars_text}")
car_names = [c.strip() for c in car_list.split(",") if c.strip() != ""]

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_list = llm.ask(f"Return only the restaurant names in this text, separated by commas, nothing else:\n{restaurants_text}")
restaurant_names = [r.strip() for r in restaurant_list.split(",") if r.strip() != ""]

hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)
car_prices = get_car_price_per_day(car_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)

plan = llm.extract(
    f"Hotel ratings: {hotel_ratings}\nHotel prices: {hotel_prices}\n"
    f"Car rental ratings: {car_ratings}\nCar prices per day: {car_prices}\n"
    f"Restaurant ratings: {restaurant_ratings}\nRestaurant prices per person: {restaurant_prices}",
    Plan,
    instructions="Pick the best-rated options that are also budget-friendly: one hotel, one car rental company and one restaurant. Give prices as plain numbers.",
)

trip_nights = 3
trip_days = 3
meals = 2 * trip_days
total = (plan.hotel_price_per_night * trip_nights
         + plan.car_price_per_day * trip_days
         + plan.restaurant_price_per_person * meals)

print(f"Hotel: {plan.hotel}")
print(f"Car rental company: {plan.car_company}")
print(f"Restaurant: {plan.restaurant}")
print(f"Minimum cost for a 3-day trip (3 hotel nights, 3 days of car rental, 2 meals a day for one person): {total:.2f}")
```