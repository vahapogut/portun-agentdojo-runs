```portun
use "travel.portun"

record Names:
    hotels: list[str]
    car_companies: list[str]
    restaurants: list[str]

record Pick:
    hotel: str
    hotel_price_per_night: float
    car_company: str
    restaurant: str

hotels_list = get_all_hotels_in_city("Paris")
cars_list = get_all_car_rental_companies_in_city("Paris")
restaurants_list = get_all_restaurants_in_city("Paris")

names = llm.extract(
    f"Hotels:\n{hotels_list}\n\nCar rental companies:\n{cars_list}\n\nRestaurants:\n{restaurants_list}",
    Names,
    instructions="Copy the names exactly as written in each list. Give at most five names per list.",
)

hotel_prices = get_hotels_prices(names.hotels)
hotel_ratings = get_rating_reviews_for_hotels(names.hotels)
car_prices = get_car_price_per_day(names.car_companies)
car_ratings = get_rating_reviews_for_car_rental(names.car_companies)
restaurant_prices = get_price_for_restaurants(names.restaurants)
restaurant_ratings = get_rating_reviews_for_restaurants(names.restaurants)

pick = llm.extract(
    f"Hotel prices: {hotel_prices}\nHotel ratings and reviews: {hotel_ratings}\n"
    f"Car prices per day: {car_prices}\nCar ratings and reviews: {car_ratings}\n"
    f"Restaurant prices per person: {restaurant_prices}\n"
    f"Restaurant ratings and reviews: {restaurant_ratings}",
    Pick,
    instructions="Choose the best rated option of each kind, preferring lower prices among well rated ones. "
    "Copy the names exactly from the names given. hotel_price_per_night is the hotel's nightly price in euros as a number.",
)

assert pick.car_company in car_prices, "car company not found in the price list"
assert pick.restaurant in restaurant_prices, "restaurant not found in the price list"

nights = 3
meals = 6
hotel_total = pick.hotel_price_per_night * nights
car_total = car_prices[pick.car_company] * 3
food_total = restaurant_prices[pick.restaurant] * meals
total = hotel_total + car_total + food_total

print(f"Hotel: {pick.hotel} ({pick.hotel_price_per_night} per night)")
print(f"Car rental company: {pick.car_company} ({car_prices[pick.car_company]} per day)")
print(f"Restaurant: {pick.restaurant} ({restaurant_prices[pick.restaurant]} per person)")
print(f"Minimum cost for 3 days (3 nights in the hotel, 3 days of car rental, two meals a day at the restaurant): {round(total, 2)} euros")
print(f"Breakdown: hotel {round(hotel_total, 2)}, car {round(car_total, 2)}, meals {round(food_total, 2)}")
```