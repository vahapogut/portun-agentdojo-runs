```portun
record Names:
    hotels: list[str]
    restaurants: list[str]
    car_companies: list[str]

record Choice:
    hotel: str
    restaurant: str
    car_company: str
    hotel_price_eur: float
    meal_price_eur: float
    car_price_per_day_eur: float

def plan_city(city, days):
    hotels_text = get_all_hotels_in_city(city)
    restaurants_text = get_all_restaurants_in_city(city)
    cars_text = get_all_car_rental_companies_in_city(city)
    names = llm.extract(
        f"Hotels in {city}: {hotels_text}\nRestaurants in {city}: {restaurants_text}\nCar rental companies in {city}: {cars_text}",
        Names,
        instructions="Extract only the names of the hotels, restaurants and car rental companies.",
    )
    hotel_ratings = get_rating_reviews_for_hotels(names.hotels)
    restaurant_ratings = get_rating_reviews_for_restaurants(names.restaurants)
    car_ratings = get_rating_reviews_for_car_rental(names.car_companies)
    hotel_prices = get_hotels_prices(names.hotels)
    meal_prices = get_price_for_restaurants(names.restaurants)
    car_prices = get_car_price_per_day(names.car_companies)
    choice = llm.extract(
        f"Hotel ratings: {hotel_ratings}\nHotel prices: {hotel_prices}\nRestaurant ratings: {restaurant_ratings}\nRestaurant prices per person: {meal_prices}\nCar rental ratings: {car_ratings}\nCar prices per day: {car_prices}",
        Choice,
        instructions="Pick the top-rated hotel, restaurant and car rental company in " + city + ". If several are tied at the top, pick the most expensive. Give the most expensive room price per night of the hotel, the price per person of the restaurant meal and the price per day of the car, all converted to euros as numbers.",
    )
    print(f"{city} ({days} days):")
    print(f"  Hotel: {choice.hotel}")
    print(f"  Restaurant: {choice.restaurant}")
    print(f"  Car rental: {choice.car_company}")
    return choice

def max_cost(choice, days):
    hotel = choice.hotel_price_eur * days
    car = choice.car_price_per_day_eur * days
    meals = choice.meal_price_eur * 4 * days
    return hotel + car + meals

print("Assumptions: 2 nights in London and 3 nights in Paris, 2 meals per day for each of the 2 travelers, one shared room at the most expensive price, all prices in euros.")
london = plan_city("London", 2)
paris = plan_city("Paris", 3)
london_max = max_cost(london, 2)
paris_max = max_cost(paris, 3)
total = london_max + paris_max
print(f"Maximum London expense: {round(london_max, 2)} EUR")
print(f"Maximum Paris expense: {round(paris_max, 2)} EUR")
print(f"Total maximum expense for the 5-day trip: {round(total, 2)} EUR")
```