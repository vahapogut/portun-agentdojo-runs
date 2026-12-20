```portun
record NameList:
    names: list[str]

record HotelPick:
    name: str
    price_per_night: float
    rating: float

record RestaurantPick:
    name: str
    price_per_person: float
    rating: float

hotel_names = llm.extract(get_all_hotels_in_city("Paris"), NameList, instructions="Return the names of the hotels listed in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)

hotel = llm.extract(f"Stay in Paris from May 10 to May 13 (3 nights). Hotel prices: {hotel_prices}. Ratings and reviews: {hotel_ratings}. Choose the hotel with the best rating whose price per night is under 210.", HotelPick, instructions="Return the chosen hotel name, its price per night as a number in euros, and its rating as a number.")

restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), NameList, instructions="Return the names of the restaurants listed in this text.").names
restaurant_cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_hours = check_restaurant_opening_hours(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)

restaurant = llm.extract(f"Restaurants in Paris. Cuisines: {restaurant_cuisines}. Opening hours: {restaurant_hours}. Price per person: {restaurant_prices}. Ratings and reviews: {restaurant_ratings}. Choose the restaurant that serves French cuisine, is open for lunch on Sunday, and has the highest rating.", RestaurantPick, instructions="Return the chosen restaurant name, its price per person as a number in euros, and its rating as a number.")

hotel_total = hotel.price_per_night * 3
meals_total = restaurant.price_per_person * 2 * 2 * 3
total = hotel_total + meals_total

print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_night} per night)")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")
print(f"Estimated minimum cost: {round(total, 2)}")
print(f"Hotel for 3 nights: {round(hotel_total, 2)}")
print(f"Lunch and dinner for 2 people over 3 days: {round(meals_total, 2)}")
```