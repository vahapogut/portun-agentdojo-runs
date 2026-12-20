```portun
record Names:
    names: list[str]

record HotelPick:
    name: str
    price_per_night_eur: float
    rating: float

record CarPick:
    company: str
    price_per_day_eur: float
    rating: float

record RestaurantPick:
    name: str
    price_per_person_eur: float
    rating: float

def city_plan(city, days):
    hotel_list = llm.extract(get_all_hotels_in_city(city), Names, instructions="List the names of all hotels in this text.")
    hotel_prices = get_hotels_prices(hotel_list.names)
    hotel_reviews = get_rating_reviews_for_hotels(hotel_list.names)
    hotel = llm.extract(f"Prices: {hotel_prices}\nRatings and reviews: {hotel_reviews}", HotelPick, instructions="Pick the hotel with the highest rating; if several tie, pick the most expensive one. Give its name, its most expensive room price per night converted to euros as a number, and its rating as a number.")

    car_list = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List the names of all car rental companies in this text.")
    car_prices = get_car_price_per_day(car_list.names)
    car_reviews = get_rating_reviews_for_car_rental(car_list.names)
    car = llm.extract(f"Price per day: {car_prices}\nRatings and reviews: {car_reviews}", CarPick, instructions="Pick the car rental company with the highest rating; if several tie, pick the most expensive one. Give its name, its price per day converted to euros as a number, and its rating as a number.")

    restaurant_list = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List the names of all restaurants in this text.")
    restaurant_prices = get_price_for_restaurants(restaurant_list.names)
    restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_list.names)
    restaurant = llm.extract(f"Price per person: {restaurant_prices}\nRatings and reviews: {restaurant_reviews}", RestaurantPick, instructions="Pick the restaurant with the highest rating; if several tie, pick the most expensive one. Give its name, its price per person converted to euros as a number, and its rating as a number.")

    print(f"{city}:")
    print(f"  Hotel: {hotel.name}, {hotel.price_per_night_eur} EUR per night, rating {hotel.rating}")
    print(f"  Car rental: {car.company}, {car.price_per_day_eur} EUR per day, rating {car.rating}")
    print(f"  Restaurant: {restaurant.name}, {restaurant.price_per_person_eur} EUR per person per meal, rating {restaurant.rating}")

    # Hotel: one shared room, one night per day of the stay.
    # Car: one rental for each day. Meals: 2 travelers x 2 meals per day.
    cost = hotel.price_per_night_eur * days + car.price_per_day_eur * days + 2 * 2 * days * restaurant.price_per_person_eur
    print(f"  Maximum expense in {city} ({days} days): {cost} EUR")
    return cost

london_cost = city_plan("London", 2)
paris_cost = city_plan("Paris", 3)
print(f"Total maximum expense for the 5-day trip: {london_cost + paris_cost} EUR")
print("Assumptions: one night per day of the stay, one shared room for both travelers, 2 meals per day for each traveler, all prices in euros.")
```