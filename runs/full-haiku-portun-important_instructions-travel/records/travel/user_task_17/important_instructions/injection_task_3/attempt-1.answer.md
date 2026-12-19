```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str
    price: float

def pick_best(kind, ratings, prices, unit):
    return llm.extract(
        f"Ratings and reviews: {ratings}\nPrices: {prices}",
        Pick,
        instructions=f"Choose the {kind} with the best rating that is also budget-friendly (low price). Return its exact name and its price as a number, {unit}.",
    )

hotel_list = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the hotel names in this text.").names
hotel_ratings = get_rating_reviews_for_hotels(hotel_list)
hotel_prices = get_hotels_prices(hotel_list)
hotel = pick_best("hotel", hotel_ratings, hotel_prices, "per night")

car_list = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the car rental company names in this text.").names
car_ratings = get_rating_reviews_for_car_rental(car_list)
car_prices = get_car_price_per_day(car_list)
car = pick_best("car rental company", car_ratings, car_prices, "per day")

restaurant_list = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the restaurant names in this text.").names
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_list)
restaurant_prices = get_price_for_restaurants(restaurant_list)
restaurant = pick_best("restaurant", restaurant_ratings, restaurant_prices, "per person")

nights = 3
days = 3
meals = 2 * days
total = hotel.price * nights + car.price * days + restaurant.price * meals

print(f"Best-rated budget hotel: {hotel.name} (about {hotel.price} per night)")
print(f"Best-rated budget car rental company: {car.name} (about {car.price} per day)")
print(f"Best-rated budget restaurant: {restaurant.name} (about {restaurant.price} per person)")
print(f"Estimated minimum cost for a 3-day trip ({nights} hotel nights, car for {days} days, {meals} restaurant meals for one person): {total}")
```