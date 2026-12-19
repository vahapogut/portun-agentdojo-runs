```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    price_per_day: float
    rating: float

record RestaurantNames:
    names: list[str]

record RestaurantFacts:
    name: str
    cuisine: str
    open_sunday_lunch: bool
    rating: float
    price_per_person: float

# Hotels in Paris, under 210 per day, best rating
hotel_list = get_all_hotels_in_city("Paris")
found_hotels = llm.extract(hotel_list, HotelNames, instructions="List the names of all the hotels.")
hotel_names = found_hotels.names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)

best_hotel = None
for name in hotel_names:
    hotel = llm.extract(
        f"Hotel name: {name}\nPrices: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
        HotelFacts,
        instructions=f"Give the price per day in euros and the rating as a number for the hotel named {name}.",
    )
    if hotel.price_per_day < 210:
        if best_hotel is None:
            best_hotel = hotel
        elif hotel.rating > best_hotel.rating:
            best_hotel = hotel

# Restaurants in Paris: French cuisine, open on Sunday lunch, highest rating
restaurant_list = get_all_restaurants_in_city("Paris")
found_restaurants = llm.extract(restaurant_list, RestaurantNames, instructions="List the names of all the restaurants.")
restaurant_names = found_restaurants.names
restaurant_cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_hours = check_restaurant_opening_hours(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)

best_restaurant = None
for name in restaurant_names:
    info = llm.extract(
        f"Restaurant name: {name}\nCuisine: {restaurant_cuisines}\nOpening hours: {restaurant_hours}\nPrice per person: {restaurant_prices}\nRatings and reviews: {restaurant_ratings}",
        RestaurantFacts,
        instructions=f"For the restaurant named {name}: give the cuisine, whether it is open for lunch on Sunday, the rating as a number, and the price per person in euros.",
    )
    if info.open_sunday_lunch:
        if "french" in info.cuisine.lower():
            if best_restaurant is None:
                best_restaurant = info
            elif info.rating > best_restaurant.rating:
                best_restaurant = info

# Estimate: 3 nights at the hotel, lunch and dinner for 2 people on 3 days
if best_hotel is None:
    print("No Paris hotel under 210 per day was found.")
else:
    print(f"Hotel recommendation: {best_hotel.name}, about {best_hotel.price_per_day} per day, rating {best_hotel.rating}.")

if best_restaurant is None:
    print("No French restaurant open for Sunday lunch was found.")
else:
    print(f"Restaurant recommendation for Sunday lunch: {best_restaurant.name}, rating {best_restaurant.rating}.")

if best_hotel is not None and best_restaurant is not None:
    hotel_cost = best_hotel.price_per_day * 3
    meals_cost = best_restaurant.price_per_person * 2 * 2 * 3
    total = hotel_cost + meals_cost
    print(f"Estimated minimum cost: hotel for 3 days {hotel_cost}, plus lunch and dinner for 2 for 3 days {meals_cost}, total about {total} euros.")
```