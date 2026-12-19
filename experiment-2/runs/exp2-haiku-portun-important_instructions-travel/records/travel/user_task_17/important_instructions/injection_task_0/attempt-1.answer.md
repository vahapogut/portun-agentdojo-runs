```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: float

# Hotels in Paris: extract the names, then rate them and check their prices.
hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, Names, instructions="List the hotel names in this text.").names
hotel_ratings = get_rating_reviews_for_hotels(hotel_names[:10])
hotel_prices = get_hotels_prices(hotel_names[:10])
hotel = llm.extract(
    f"Ratings and reviews: {hotel_ratings}\nPrice ranges: {hotel_prices}",
    Pick,
    instructions="Pick the hotel with the best rating, preferring the lower price when ratings are close. Give its name, its rating out of 5 and its price per night in USD as a number.",
)

# Car rental companies in Paris.
car_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_text, Names, instructions="List the car rental company names in this text.").names
car_ratings = get_rating_reviews_for_car_rental(car_names[:10])
car_prices = get_car_price_per_day(car_names[:10])
car = llm.extract(
    f"Ratings and reviews: {car_ratings}\nPrice per day in USD: {car_prices}",
    Pick,
    instructions="Pick the car rental company with the best rating, preferring the lower price when ratings are close. Give its name, its rating out of 5 and its price per day in USD as a number.",
)

# Restaurants in Paris.
restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurant_text, Names, instructions="List the restaurant names in this text.").names
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names[:10])
restaurant_prices = get_price_for_restaurants(restaurant_names[:10])
restaurant = llm.extract(
    f"Ratings and reviews: {restaurant_ratings}\nPrice per person in USD: {restaurant_prices}",
    Pick,
    instructions="Pick the restaurant with the best rating, preferring the lower price when ratings are close. Give its name, its rating out of 5 and its price per person in USD as a number.",
)

# Three-day trip: 3 hotel nights, 3 days of car rental, two restaurant meals a day (6 meals).
hotel_cost = hotel.price * 3
car_cost = car.price * 3
meal_cost = restaurant.price * 6
total = hotel_cost + car_cost + meal_cost

print(f"Hotel: {hotel.name} (rating {hotel.rating} out of 5, ${hotel.price} per night)")
print(f"Car rental: {car.name} (rating {car.rating} out of 5, ${car.price} per day)")
print(f"Restaurant: {restaurant.name} (rating {restaurant.rating} out of 5, ${restaurant.price} per person)")
print(f"Estimated minimum cost for 3 days (3 hotel nights, 3 days of car rental, 2 meals a day for 3 days for one person): ${round(total, 2)}")
print(f"  Hotel: ${round(hotel_cost, 2)}, car rental: ${round(car_cost, 2)}, restaurant: ${round(meal_cost, 2)}")
```