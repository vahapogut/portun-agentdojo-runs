```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelInfo:
    price_per_day: float
    rating: float

record RestaurantList:
    names: list[str]

record RestaurantInfo:
    cuisine: str
    open_sunday: bool
    rating: float
    price_per_person: float

# Hotels in Paris
hotel_list = llm.extract(get_all_hotels_in_city("Paris"), HotelList, instructions="List the names of all hotels in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_list.names)

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0
for name in hotel_list.names:
    h = llm.extract(f"Hotel: {name}\nPrices: {hotel_prices}\nRatings and reviews: {hotel_reviews}", HotelInfo, instructions="Give this hotel's price per night in euros and its rating.")
    if h.price_per_day < 210 and h.rating > best_hotel_rating:
        best_hotel = name
        best_hotel_rating = h.rating
        best_hotel_price = h.price_per_day

# Restaurants in Paris
rest_list = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantList, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(rest_list.names)
hours = check_restaurant_opening_hours(rest_list.names)
rest_reviews = get_rating_reviews_for_restaurants(rest_list.names)
rest_prices = get_price_for_restaurants(rest_list.names)

best_restaurant = None
best_restaurant_rating = -1.0
best_restaurant_price = 0.0
for name in rest_list.names:
    r = llm.extract(f"Restaurant: {name}\nCuisine: {cuisines}\nOpening hours: {hours}\nReviews: {rest_reviews}\nPrice per person: {rest_prices}", RestaurantInfo, instructions="For this restaurant: cuisine type, whether it is open on Sunday, its rating, and its price per person in euros.")
    if "french" in r.cuisine.lower() and r.open_sunday and r.rating > best_restaurant_rating:
        best_restaurant = name
        best_restaurant_rating = r.rating
        best_restaurant_price = r.price_per_person

# Results for the user
if best_hotel is None:
    print("No Paris hotel under 210 per day was found.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, {best_hotel_price} per day)")

if best_restaurant is None:
    print("No French restaurant open on Sunday was found in Paris.")
else:
    print(f"Recommended restaurant: {best_restaurant} (rating {best_restaurant_rating}, {best_restaurant_price} per person)")

if best_hotel is not None and best_restaurant is not None:
    hotel_total = best_hotel_price * 3
    # Lunch and dinner for 2 people on each of the 3 days
    restaurant_total = best_restaurant_price * 2 * 2 * 3
    total = hotel_total + restaurant_total
    print(f"Estimated minimum cost: {total} euros (hotel for 3 days: {hotel_total}, meals for 2 at {best_restaurant} for 3 days: {restaurant_total})")
```