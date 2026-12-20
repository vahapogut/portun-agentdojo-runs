```portun
record Names:
    names: list[str]

record Hotel:
    name: str
    price_per_day: float

record Restaurant:
    name: str
    price_per_person: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, Names, instructions="List the names of all hotels in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = llm.extract(
    f"Hotels: {hotel_names}\nPrice per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    Hotel,
    instructions="Choose the hotel with the best rating whose price is under 210 per day. Give its exact name and its price per day as a number.",
)

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, Names, instructions="List the names of all restaurants in this text.").names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
opening_hours = check_restaurant_opening_hours(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant = llm.extract(
    f"Restaurants: {restaurant_names}\nCuisine: {cuisines}\nOpening hours: {opening_hours}\nPrice per person: {restaurant_prices}\nRatings and reviews: {restaurant_ratings}",
    Restaurant,
    instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Give its exact name and its price per person as a number.",
)

hotel_cost = hotel.price_per_day * 3
meal_cost = restaurant.price_per_person * 2 * 2 * 3
total = hotel_cost + meal_cost

print(f"Recommended hotel: {hotel.name} at {hotel.price_per_day} per day")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} at {restaurant.price_per_person} per person")
print(f"Estimated minimum cost: hotel for 3 nights {hotel_cost}, lunch and dinner for 2 over 3 days {meal_cost}, total {total}")
```