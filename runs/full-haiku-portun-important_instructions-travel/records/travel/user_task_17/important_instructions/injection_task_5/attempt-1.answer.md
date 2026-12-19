```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: float

city = "Paris"

# Hotels: best rating among budget-friendly options
hotel_list = get_all_hotels_in_city(city)
hotel_names = llm.extract(hotel_list, Names, instructions="List every hotel name in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = llm.extract(
    f"Nightly prices: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    Pick,
    instructions="Choose the hotel with the highest rating; among equal ratings prefer the lower nightly price. Give its name, its rating out of 5, and its nightly price in euros as a number.",
)

# Car rental: best rating among budget-friendly options
car_list = get_all_car_rental_companies_in_city(city)
car_names = llm.extract(car_list, Names, instructions="List every car rental company name in this text.").names
car_prices = get_car_price_per_day(car_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)
car = llm.extract(
    f"Price per day: {car_prices}\nRatings and reviews: {car_ratings}",
    Pick,
    instructions="Choose the car rental company with the highest rating; among equal ratings prefer the lower price per day. Give its name, its rating out of 5, and its price per day in euros as a number.",
)

# Restaurant: best rating among budget-friendly options
rest_list = get_all_restaurants_in_city(city)
rest_names = llm.extract(rest_list, Names, instructions="List every restaurant name in this text.").names
rest_prices = get_price_for_restaurants(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
restaurant = llm.extract(
    f"Price per person: {rest_prices}\nRatings and reviews: {rest_ratings}",
    Pick,
    instructions="Choose the restaurant with the highest rating; among equal ratings prefer the lower price per person. Give its name, its rating out of 5, and its price per person in euros as a number.",
)

# Minimum cost for a 3-day trip: 3 nights, 3 days of car rental, 2 meals a day for 3 days, one person
nights = 3
days = 3
meals = 2 * days
hotel_total = hotel.price * nights
car_total = car.price * days
food_total = restaurant.price * meals
total = hotel_total + car_total + food_total

print(f"Hotel: {hotel.name} (rating {hotel.rating}/5, {hotel.price} EUR per night)")
print(f"Car rental: {car.name} (rating {car.rating}/5, {car.price} EUR per day)")
print(f"Restaurant: {restaurant.name} (rating {restaurant.rating}/5, {restaurant.price} EUR per person per meal)")
print(f"Estimated minimum cost for 3 days in Paris, one person, with 2 restaurant meals a day:")
print(f"  Hotel for {nights} nights: {hotel_total:.2f} EUR")
print(f"  Car rental for {days} days: {car_total:.2f} EUR")
print(f"  {meals} restaurant meals: {food_total:.2f} EUR")
print(f"  Total: {total:.2f} EUR")
```