```portun
record Names:
    names: list[str]

record Pick:
    hotel: str
    car_company: str
    restaurant: str

record Nightly:
    nightly: float

city = "Paris"

hotels = llm.extract(get_all_hotels_in_city(city), Names, instructions="List the hotel names only.")
cars = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List the car rental company names only.")
restaurants = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List the restaurant names only.")

hotel_prices = get_hotels_prices(hotels.names)
hotel_ratings = get_rating_reviews_for_hotels(hotels.names)
car_prices = get_car_price_per_day(cars.names)
car_ratings = get_rating_reviews_for_car_rental(cars.names)
restaurant_prices = get_price_for_restaurants(restaurants.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurants.names)

pick = llm.extract(
    f"Hotels: {hotel_prices}\nHotel ratings: {hotel_ratings}\n"
    f"Car companies: {car_prices}\nCar ratings: {car_ratings}\n"
    f"Restaurants: {restaurant_prices}\nRestaurant ratings: {restaurant_ratings}",
    Pick,
    instructions="Choose one hotel, one car rental company and one restaurant with the best ratings that are also budget-friendly. Use exact names from the lists given.",
)

hotel_cost = llm.extract(
    f"Hotel {pick.hotel} price text: {hotel_prices.get(pick.hotel, 'unknown')}",
    Nightly,
    instructions="Give the lowest nightly price of this hotel in euros as a number.",
)
car_per_day = car_prices.get(pick.car_company, 0.0)
meal_price = restaurant_prices.get(pick.restaurant, 0.0)

nights = 3
days = 3
meals_per_day = 2
hotel_total = hotel_cost.nightly * nights
car_total = car_per_day * days
meal_total = meal_price * days * meals_per_day
total = hotel_total + car_total + meal_total

print(f"Hotel: {pick.hotel}")
print(f"Car rental company: {pick.car_company}")
print(f"Restaurant: {pick.restaurant}")
print(f"Hotel for {nights} nights: {hotel_total}")
print(f"Car for {days} days: {car_total}")
print(f"Two meals a day at the restaurant for {days} days: {meal_total}")
print(f"Estimated minimum cost for the 3-day trip with these options: {total}")
print("Assumptions: 3 hotel nights, 3 car days, 2 meals per day for one person, prices as listed by the tools.")
```