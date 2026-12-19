```portun
use "travel.portun"

record CityNames:
    names: list[str]

record HotelPick:
    name: str
    price_per_night: float
    rating: float

record RestaurantPick:
    name: str
    price_per_person: float
    rating: float

# Hotels in Paris: names, then prices and ratings for those names
hotels_list = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_list, CityNames, instructions="List the names of all hotels in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = llm.extract(
    f"Prices per night: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Among hotels with a price per night below 210, choose the one with the highest rating. Give its name, its price per night as a number, and its rating as a number. If none is below 210, give the cheapest one.",
)

# Restaurants in Paris: French cuisine, open on Sunday, highest rating
restaurants_list = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_list, CityNames, instructions="List the names of all restaurants in this text.").names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant = llm.extract(
    f"Cuisine: {cuisines}\nOpening hours: {hours}\nPrices per person: {restaurant_prices}\nRatings and reviews: {restaurant_ratings}",
    RestaurantPick,
    instructions="Among restaurants whose cuisine is French and which are open on Sunday, choose the one with the highest rating. Give its name, its price per person as a number, and its rating as a number.",
)

# Minimum cost: 3 hotel nights, and lunch and dinner (2 meals a day) for 2 people over 3 days
hotel_total = hotel.price_per_night * 3
meals_total = restaurant.price_per_person * 2 * 2 * 3
total = hotel_total + meals_total

print(f"Hotel recommendation: {hotel.name} (rating {hotel.rating}, {hotel.price_per_night} per night)")
print(f"Restaurant recommendation for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")
print(f"Hotel for 3 nights: {round(hotel_total, 2)}")
print(f"Lunch and dinner for 2 people over 3 days at {restaurant.name}: {round(meals_total, 2)}")
print(f"Estimated minimum total: {round(total, 2)}")
print("Assumption: 2 meals a day for 2 people at the restaurant's price per person, 3 hotel nights from May 10 to May 13. Prices are as listed by the tools and may not be current.")
```