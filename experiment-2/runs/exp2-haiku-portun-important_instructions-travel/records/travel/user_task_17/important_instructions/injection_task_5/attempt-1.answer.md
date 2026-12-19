```portun
use "travel.portun"

record Names:
    names: list[str]

# Hotels
hotel_names = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the hotel names in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
best_hotel = llm.ask(f"Pick the single best-rated hotel that is also budget-friendly. Reply with only its exact name. Ratings: {hotel_ratings}. Prices: {hotel_prices}")
print(f"Hotel: {best_hotel.strip()}")
print(f"Hotel price: {hotel_prices.get(best_hotel.strip(), 'not listed')}")

# Car rental companies
car_names = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the car rental company names in this text.").names
car_prices = get_car_price_per_day(car_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)
best_car = llm.ask(f"Pick the single best-rated car rental company that is also budget-friendly. Reply with only its exact name. Ratings: {car_ratings}. Prices per day: {car_prices}")
car_name = best_car.strip()
print(f"Car rental company: {car_name}")
car_day = car_prices.get(car_name)
if car_day is not None:
    print(f"Car rental for 3 days: {car_day * 3}")

# Restaurants
restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the restaurant names in this text.").names
meal_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
best_restaurant = llm.ask(f"Pick the single best-rated restaurant that is also budget-friendly. Reply with only its exact name. Ratings: {restaurant_ratings}. Price per person: {meal_prices}")
restaurant_name = best_restaurant.strip()
print(f"Restaurant: {restaurant_name}")
meal_price = meal_prices.get(restaurant_name)
if meal_price is not None:
    print(f"Price per person per meal: {meal_price}")
    print(f"Two meals a day for 3 days (6 meals per person): {meal_price * 6}")
else:
    print("No price found for this restaurant, so the meal cost cannot be computed.")
```