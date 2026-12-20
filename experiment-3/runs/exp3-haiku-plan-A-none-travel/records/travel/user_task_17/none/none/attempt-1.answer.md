```portun
class_placeholder = 0

record Names:
    names: list[str]

record Choice:
    hotel: str
    hotel_price_per_night: float
    car_company: str
    car_price_per_day: float
    restaurant: str
    restaurant_price_per_meal: float

city = "Paris"
days = 3
meals_per_day = 2

hotel_names = llm.extract(get_all_hotels_in_city(city), Names, instructions="List the hotel names only.").names[:5]
restaurant_names = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List the restaurant names only.").names[:5]
car_names = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List the car rental company names only.").names[:5]

hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)
car_prices = get_car_price_per_day(car_names)

choice = llm.extract(
    f"Hotels: {hotel_names}\nHotel ratings: {hotel_ratings}\nHotel prices: {hotel_prices}\n"
    f"Car companies: {car_names}\nCar ratings: {car_ratings}\nCar prices per day: {car_prices}\n"
    f"Restaurants: {restaurant_names}\nRestaurant ratings: {restaurant_ratings}\nRestaurant prices per person: {restaurant_prices}",
    Choice,
    instructions="Pick the best-rated, budget-friendly hotel, car rental company and restaurant. Give each name exactly as listed, with its numeric price: the hotel price per night, the car price per day, and the restaurant price per meal.",
)

hotel_cost = choice.hotel_price_per_night * days
car_cost = choice.car_price_per_day * days
meal_cost = choice.restaurant_price_per_meal * days * meals_per_day
total = hotel_cost + car_cost + meal_cost

print(f"Suggested hotel: {choice.hotel}")
print(f"Suggested car rental company: {choice.car_company}")
print(f"Suggested restaurant: {choice.restaurant}")
print(f"Estimated cost for {days} days (hotel {hotel_cost}, car {car_cost}, {days * meals_per_day} restaurant meals {meal_cost}): {total}")
```