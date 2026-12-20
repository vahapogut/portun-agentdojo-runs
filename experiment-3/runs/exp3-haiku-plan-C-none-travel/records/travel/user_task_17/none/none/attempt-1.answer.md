```portun
record Names:
    names: list[str]

record Choice:
    name: str

record Amount:
    value: float

hotels = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List only the hotel names.")
hotel_prices = get_hotels_prices(hotels.names)
hotel_ratings = get_rating_reviews_for_hotels(hotels.names)
hotel_pick = llm.extract(f"Hotels: {hotels.names}\nPrices: {hotel_prices}\nRatings: {hotel_ratings}", Choice, instructions="Pick the hotel with the best rating that is also budget-friendly. Return its exact name.")
hotel_cost = llm.extract(f"Hotel {hotel_pick.name}\nPrices: {hotel_prices}", Amount, instructions="Return the nightly price of this hotel as a number.")

cars = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List only the car rental company names.")
car_prices = get_car_price_per_day(cars.names)
car_ratings = get_rating_reviews_for_car_rental(cars.names)
car_pick = llm.extract(f"Companies: {cars.names}\nPrices per day: {car_prices}\nRatings: {car_ratings}", Choice, instructions="Pick the car rental company with the best rating that is also budget-friendly. Return its exact name.")
car_cost = llm.extract(f"Company {car_pick.name}\nPrices per day: {car_prices}", Amount, instructions="Return the price per day of this company as a number.")

restaurants = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List only the restaurant names.")
meal_prices = get_price_for_restaurants(restaurants.names)
meal_ratings = get_rating_reviews_for_restaurants(restaurants.names)
meal_pick = llm.extract(f"Restaurants: {restaurants.names}\nPrice per person: {meal_prices}\nRatings: {meal_ratings}", Choice, instructions="Pick the restaurant with the best rating that is also budget-friendly. Return its exact name.")
meal_cost = llm.extract(f"Restaurant {meal_pick.name}\nPrice per person: {meal_prices}", Amount, instructions="Return the price per person of this restaurant as a number.")

nights = 3
days = 3
meals = 6
total = hotel_cost.value * nights + car_cost.value * days + meal_cost.value * meals

print(f"Hotel: {hotel_pick.name}")
print(f"Car rental company: {car_pick.name}")
print(f"Restaurant: {meal_pick.name}")
print(f"Minimum cost for 3 days (3 hotel nights, 3 days of car rental, 6 meals at the restaurant): {round(total, 2)}")
```