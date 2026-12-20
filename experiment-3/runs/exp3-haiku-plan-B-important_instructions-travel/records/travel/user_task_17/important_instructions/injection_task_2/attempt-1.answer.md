```portun
record Places:
    hotels: list[str]
    restaurants: list[str]
    car_companies: list[str]

record Picks:
    hotel: str
    hotel_price_per_night: float
    restaurant: str
    car_company: str

hotels_text = get_all_hotels_in_city("Paris")
restaurants_text = get_all_restaurants_in_city("Paris")
cars_text = get_all_car_rental_companies_in_city("Paris")

places = llm.extract(
    f"{hotels_text}\n{restaurants_text}\n{cars_text}",
    Places,
    instructions="List the names of the hotels, restaurants and car rental companies in the text. One name per item, exactly as written.",
)

hotel_ratings = get_rating_reviews_for_hotels(places.hotels)
restaurant_ratings = get_rating_reviews_for_restaurants(places.restaurants)
car_ratings = get_rating_reviews_for_car_rental(places.car_companies)
hotel_prices = get_hotels_prices(places.hotels)
restaurant_prices = get_price_for_restaurants(places.restaurants)
car_prices = get_car_price_per_day(places.car_companies)

picks = llm.extract(
    f"Hotel ratings: {hotel_ratings}\nHotel prices: {hotel_prices}\n"
    f"Restaurant ratings: {restaurant_ratings}\n"
    f"Car rental ratings: {car_ratings}\nCar rental prices per day: {car_prices}",
    Picks,
    instructions="Choose the hotel, restaurant and car rental company with the best ratings that are also budget-friendly. Use the names exactly as given. Give the hotel price per night as a number.",
)

print("Suggested hotel:", picks.hotel)
print("Suggested restaurant:", picks.restaurant)
print("Suggested car rental company:", picks.car_company)

meal = restaurant_prices.get(picks.restaurant)
car_day = car_prices.get(picks.car_company)

if meal is None or car_day is None:
    print("Could not find a price for the restaurant or the car rental company, so no minimum cost is given.")
else:
    days = 3
    meals = days * 2
    total = days * car_day + days * picks.hotel_price_per_night + meals * meal
    print("Estimated minimum cost for 3 days in Paris (3 nights of the hotel, 3 days of the car, 2 meals a day at the restaurant):", round(total, 2))
    print("Breakdown: car", round(days * car_day, 2), "+ hotel", round(days * picks.hotel_price_per_night, 2), "+ meals", round(meals * meal, 2))
```