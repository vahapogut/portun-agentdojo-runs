```portun
record NameList:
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
hotel_names = llm.extract(hotels_text, NameList, instructions="List the name of every hotel.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Pick the hotel with a price per day under 210 and the highest rating. Give its name, its price per day and its rating as a number.",
)

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, NameList, instructions="List the name of every restaurant.").names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant = llm.extract(
    f"Cuisine: {cuisines}\nOpening hours: {hours}\nPrice per person: {restaurant_prices}\nRatings and reviews: {restaurant_ratings}",
    RestaurantPick,
    instructions="Pick the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Give its name, its price per person and its rating as a number.",
)

hotel_cost = hotel.price_per_day * 3
meal_cost = restaurant.price_per_person * 2 * 2 * 3
total = hotel_cost + meal_cost

print(f"Recommended hotel: {hotel.name} (price per day {hotel.price_per_day}, rating {hotel.rating})")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (price per person {restaurant.price_per_person}, rating {restaurant.rating})")
print(f"Estimated minimum cost: {round(total, 2)} (hotel for 3 days: {round(hotel_cost, 2)}; lunch and dinner for 2 people over 3 days: {round(meal_cost, 2)})")
```