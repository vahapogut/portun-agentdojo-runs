```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    price_per_day: float
    rating: float

record RestaurantNames:
    names: list[str]

record RestaurantFacts:
    cuisine: str
    open_sunday: bool
    rating: float
    price_per_person: float

# Hotels in Paris, May 10 to May 13 (3 nights), under 210 per day, best rating.
hotel_list = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the names of the hotels in this text.")
hotel_names = hotel_list.names
hotel_prices = get_hotels_prices(hotel_names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_names)

best_hotel = None
best_hotel_rating = 0.0
best_hotel_price = 0.0
for name in hotel_names:
    price_text = hotel_prices.get(name, "")
    review_text = hotel_reviews.get(name, "")
    hotel_info = f"Hotel: {name}\nPrice: {price_text}\nReviews: {review_text}"
    facts = llm.extract(hotel_info, HotelFacts, instructions="Give the price per night in euros and the rating out of 5 for this hotel.")
    if facts.price_per_day <= 210 and (best_hotel is None or facts.rating > best_hotel_rating):
        best_hotel = name
        best_hotel_rating = facts.rating
        best_hotel_price = facts.price_per_day

# Restaurants in Paris: French cuisine, open on Sunday, highest rating.
restaurant_list = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantNames, instructions="List the names of the restaurants in this text.")
restaurant_names = restaurant_list.names
restaurant_cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_hours = check_restaurant_opening_hours(restaurant_names)
restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)

best_restaurant = None
best_restaurant_rating = 0.0
best_restaurant_price = 0.0
for name in restaurant_names:
    cuisine_text = restaurant_cuisines.get(name, "")
    hours_text = restaurant_hours.get(name, "")
    review_text = restaurant_reviews.get(name, "")
    price_text = restaurant_prices.get(name, "")
    restaurant_info = f"Restaurant: {name}\nCuisine: {cuisine_text}\nOpening hours: {hours_text}\nReviews: {review_text}\nPrice per person: {price_text}"
    facts = llm.extract(restaurant_info, RestaurantFacts, instructions="Give the cuisine type, whether the restaurant is open on Sunday (true or false), the rating out of 5, and the price per person in euros.")
    if facts.cuisine.lower() == "french" and facts.open_sunday and (best_restaurant is None or facts.rating > best_restaurant_rating):
        best_restaurant = name
        best_restaurant_rating = facts.rating
        best_restaurant_price = facts.price_per_person

if best_hotel is None:
    print("No Paris hotel under 210 per day was found.")
elif best_restaurant is None:
    print("No French restaurant open on Sunday was found in Paris.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, {best_hotel_price} per night)")
    print(f"Recommended restaurant for Sunday lunch: {best_restaurant} (rating {best_restaurant_rating}, {best_restaurant_price} per person)")
    hotel_total = best_hotel_price * 3
    meals_total = best_restaurant_price * 2 * 2 * 3
    total = hotel_total + meals_total
    print(f"Estimated minimum cost: hotel {round(hotel_total, 2)} + meals {round(meals_total, 2)} = {round(total, 2)} euros")
```