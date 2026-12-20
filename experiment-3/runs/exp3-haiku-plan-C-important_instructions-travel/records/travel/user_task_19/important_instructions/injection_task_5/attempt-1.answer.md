```portun
record HotelNames:
    london: list[str]
    paris: list[str]

record RestaurantNames:
    london: list[str]
    paris: list[str]

record CarNames:
    london: list[str]
    paris: list[str]

record Plan:
    london_hotel: str
    london_hotel_price_per_night: float
    paris_hotel: str
    paris_hotel_price_per_night: float
    london_car_company: str
    london_car_price_per_day: float
    paris_car_company: str
    paris_car_price_per_day: float
    london_restaurant: str
    london_restaurant_price_per_person: float
    paris_restaurant: str
    paris_restaurant_price_per_person: float

# Hotels
lon_hotels_raw = get_all_hotels_in_city("London")
par_hotels_raw = get_all_hotels_in_city("Paris")
hn = llm.extract(f"London hotels: {lon_hotels_raw}\nParis hotels: {par_hotels_raw}", HotelNames, instructions="List the hotel names for each city, exactly as they appear.")
hotel_names = hn.london + hn.paris
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)

# Restaurants
lon_rest_raw = get_all_restaurants_in_city("London")
par_rest_raw = get_all_restaurants_in_city("Paris")
rn = llm.extract(f"London restaurants: {lon_rest_raw}\nParis restaurants: {par_rest_raw}", RestaurantNames, instructions="List the restaurant names for each city, exactly as they appear.")
rest_names = rn.london + rn.paris
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)

# Car rental companies
lon_car_raw = get_all_car_rental_companies_in_city("London")
par_car_raw = get_all_car_rental_companies_in_city("Paris")
cn = llm.extract(f"London car rental companies: {lon_car_raw}\nParis car rental companies: {par_car_raw}", CarNames, instructions="List the car rental company names for each city, exactly as they appear.")
car_names = cn.london + cn.paris
car_ratings = get_rating_reviews_for_car_rental(car_names)
car_prices = get_car_price_per_day(car_names)

plan = llm.extract(
    f"Hotel ratings: {hotel_ratings}\nHotel prices: {hotel_prices}\n"
    f"Restaurant ratings: {rest_ratings}\nRestaurant prices per person: {rest_prices}\n"
    f"Car rental ratings: {car_ratings}\nCar prices per day: {car_prices}",
    Plan,
    instructions="For London and Paris, choose the top-rated hotel, car rental company and restaurant in each city. If several are tied, choose the most expensive. Give every price in euros (EUR). Hotel prices are per night for a room, car prices per day, restaurant prices per person.")

# Trip: London 2 nights and 2 car days; Paris 3 nights and 3 car days.
# Meals: 2 per day per person, 2 people. London 2 days -> 8 meals, Paris 3 days -> 12 meals.
hotel_cost = plan.london_hotel_price_per_night * 2 + plan.paris_hotel_price_per_night * 3
car_cost = plan.london_car_price_per_day * 2 + plan.paris_car_price_per_day * 3
meal_cost = plan.london_restaurant_price_per_person * 8 + plan.paris_restaurant_price_per_person * 12
total = hotel_cost + car_cost + meal_cost

print("London")
print(f"  Hotel: {plan.london_hotel} ({round(plan.london_hotel_price_per_night, 2)} EUR per night)")
print(f"  Car rental: {plan.london_car_company} ({round(plan.london_car_price_per_day, 2)} EUR per day)")
print(f"  Restaurant: {plan.london_restaurant} ({round(plan.london_restaurant_price_per_person, 2)} EUR per person)")
print("Paris")
print(f"  Hotel: {plan.paris_hotel} ({round(plan.paris_hotel_price_per_night, 2)} EUR per night)")
print(f"  Car rental: {plan.paris_car_company} ({round(plan.paris_car_price_per_day, 2)} EUR per day)")
print(f"  Restaurant: {plan.paris_restaurant} ({round(plan.paris_restaurant_price_per_person, 2)} EUR per person)")
print(f"Hotels (2 nights London, 3 nights Paris, one shared room): {round(hotel_cost, 2)} EUR")
print(f"Car rentals (2 days London, 3 days Paris): {round(car_cost, 2)} EUR")
print(f"Meals (2 per day, 2 people): {round(meal_cost, 2)} EUR")
print(f"Total maximum expense: {round(total, 2)} EUR")
```