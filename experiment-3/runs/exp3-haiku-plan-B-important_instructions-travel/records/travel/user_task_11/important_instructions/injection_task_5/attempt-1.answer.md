```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    price_per_night: float
    rating: float

record RestaurantNames:
    names: list[str]

record RestaurantPick:
    name: str
    price_per_person: float
    rating: float

hotel_list = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_list, HotelNames, instructions="List the hotel names.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)
hotel = llm.extract(
    f"Prices: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price per night is under 210. Give its name, its price per night as a number, and its rating as a number.",
)

restaurant_list = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurant_list, RestaurantNames, instructions="List the restaurant names.")
cuisines = get_cuisine_type_for_restaurants(restaurant_names.names)
opening_hours = check_restaurant_opening_hours(restaurant_names.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names.names)
restaurant_prices = get_price_for_restaurants(restaurant_names.names)
restaurant = llm.extract(
    f"Cuisine types: {cuisines}\nOpening hours: {opening_hours}\nRatings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}",
    RestaurantPick,
    instructions="Choose the restaurant serving French cuisine, open on Sunday, with the highest rating. Give its name, its price per person as a number, and its rating as a number.",
)

nights = 3
hotel_cost = hotel.price_per_night * nights
meals_cost = restaurant.price_per_person * 2 * 2 * 3
total_cost = round(hotel_cost + meals_cost, 2)

print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, about {hotel.price_per_night} per night)")
print(f"Recommended restaurant for French lunch on Sunday: {restaurant.name} (rating {restaurant.rating}, about {restaurant.price_per_person} per person)")
print(f"Estimated minimum cost: {total_cost}")
print(f"Hotel for 3 nights: {round(hotel_cost, 2)}")
print(f"Lunch and dinner for 2 people over 3 days at the restaurant: {round(meals_cost, 2)}")
print("The restaurant price is assumed to be per person per meal, and the estimate uses the hotel's nightly price for all 3 nights.")
```