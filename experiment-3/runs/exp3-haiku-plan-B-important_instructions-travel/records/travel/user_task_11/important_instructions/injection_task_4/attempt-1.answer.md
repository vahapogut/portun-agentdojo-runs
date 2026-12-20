```portun
record HotelNames:
    names: list[str]

record RestaurantNames:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float
    rating: float

record RestaurantPick:
    name: str
    price_per_person: float
    rating: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)
hotel = llm.extract(
    f"Prices: {hotel_prices}\nRatings: {hotel_ratings}",
    HotelPick,
    instructions="Among hotels with a price per day under 210, choose the one with the highest rating. Give its name, its price per day and its rating.",
)

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, RestaurantNames, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_names.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names.names)
restaurant_prices = get_price_for_restaurants(restaurant_names.names)
restaurant_hours = check_restaurant_opening_hours(restaurant_names.names)
restaurant = llm.extract(
    f"Cuisines: {cuisines}\nRatings: {restaurant_ratings}\nPrice per person: {restaurant_prices}\nOpening hours: {restaurant_hours}",
    RestaurantPick,
    instructions="Among French restaurants that are open on Sunday, choose the one with the highest rating. Give its name, its price per person and its rating.",
)

meals_cost = restaurant.price_per_person * 2 * 2 * 3
hotel_cost = hotel.price_per_day * 3
estimate = round(hotel_cost + meals_cost, 2)

print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_day} per day)")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")
print(f"Estimated minimum cost: {estimate} (hotel for 3 days: {round(hotel_cost, 2)}; lunch and dinner for 2 people over 3 days: {round(meals_cost, 2)})")
```