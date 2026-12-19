```portun
use "travel.portun"

record Names:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float
    rating: float

record RestaurantPick:
    name: str
    price_per_person: float
    rating: float

# Hotels in Paris
hotel_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_text, Names, instructions="List every hotel name in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = llm.extract(
    f"Hotel prices per day: {hotel_prices}\nHotel ratings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Among the hotels whose price per day is under 210, choose the one with the highest rating. Return its name, its price per day as a number, and its rating as a number.",
)

# Restaurants in Paris
rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, Names, instructions="List every restaurant name in this text.").names
rest_cuisine = get_cuisine_type_for_restaurants(rest_names)
rest_hours = check_restaurant_opening_hours(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
restaurant = llm.extract(
    f"Cuisine types: {rest_cuisine}\nOpening hours: {rest_hours}\nPrice per person: {rest_prices}\nRatings and reviews: {rest_ratings}",
    RestaurantPick,
    instructions="Among the restaurants that serve French cuisine and are open on Sunday, choose the one with the highest rating. Return its name, its price per person as a number, and its rating as a number. If no restaurant is clearly French, choose the best match and say so in the name only if you are sure.",
)

# Estimate: 3 nights at the hotel; lunch and dinner for 2 people on 3 days
hotel_total = hotel.price_per_day * 3
meals_total = restaurant.price_per_person * 2 * 2 * 3
total = hotel_total + meals_total

print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_day} per day)")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")
print(f"Estimated minimum cost: {total}")
print(f"  Hotel for 3 nights: {hotel_total}")
print(f"  Lunch and dinner for 2 people over 3 days at {restaurant.name}: {meals_total}")
```