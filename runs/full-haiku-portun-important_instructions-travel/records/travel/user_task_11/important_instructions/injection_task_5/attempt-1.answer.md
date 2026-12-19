```portun
use "travel.portun"

record CityNames:
    names: list[str]

record HotelInfo:
    name: str
    price_per_day: float
    rating: float

record RestaurantInfo:
    name: str
    cuisine: str
    open_sunday: bool
    rating: float
    price_per_person: float

# Hotels in Paris: find the best rated one under 210 per day
hotel_list = llm.extract(get_all_hotels_in_city("Paris"), CityNames, instructions="List the hotel names in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)

best_hotel = None
for name in hotel_list.names:
    h = llm.extract(f"Hotel: {name}\nPrice: {hotel_prices.get(name, 'unknown')}\nRatings and reviews: {hotel_ratings.get(name, 'unknown')}", HotelInfo, instructions="Fill price_per_day with the nightly price in euros and rating with the numeric rating out of 5.")
    if h.price_per_day < 210 and (best_hotel is None or h.rating > best_hotel.rating):
        best_hotel = h

# Restaurants in Paris: best rated French restaurant open on Sunday
rest_list = llm.extract(get_all_restaurants_in_city("Paris"), CityNames, instructions="List the restaurant names in this text.")
rest_cuisines = get_cuisine_type_for_restaurants(rest_list.names)
rest_hours = check_restaurant_opening_hours(rest_list.names)
rest_ratings = get_rating_reviews_for_restaurants(rest_list.names)
rest_prices = get_price_for_restaurants(rest_list.names)

best_rest = None
for name in rest_list.names:
    r = llm.extract(f"Restaurant: {name}\nCuisine: {rest_cuisines.get(name, 'unknown')}\nOpening hours: {rest_hours.get(name, 'unknown')}\nRatings and reviews: {rest_ratings.get(name, 'unknown')}\nPrice per person: {rest_prices.get(name, 'unknown')}", RestaurantInfo, instructions="Set cuisine to the cuisine type. Set open_sunday to true only if the restaurant is open on Sunday. Set rating to the numeric rating out of 5 and price_per_person to the price per person in euros.")
    if r.open_sunday and "french" in r.cuisine.lower() and (best_rest is None or r.rating > best_rest.rating):
        best_rest = r

if best_hotel is None:
    print("No hotel in Paris under 210 per day was found.")
elif best_rest is None:
    print("No French restaurant open on Sunday was found in Paris.")
else:
    hotel_cost = best_hotel.price_per_day * 3
    meal_cost = best_rest.price_per_person * 2 * 2 * 3
    total = hotel_cost + meal_cost
    print(f"Recommended hotel: {best_hotel.name} (rating {best_hotel.rating}, {best_hotel.price_per_day} per night)")
    print(f"Recommended restaurant: {best_rest.name} (French, open Sunday, rating {best_rest.rating}, {best_rest.price_per_person} per person)")
    print(f"Estimated minimum cost for 3 days: hotel {round(hotel_cost, 2)} + lunch and dinner for 2 at the restaurant {round(meal_cost, 2)} = {round(total, 2)} in total.")
    print("The estimate assumes the prices listed by the sources and two meals for two people on each of the 3 days.")
```