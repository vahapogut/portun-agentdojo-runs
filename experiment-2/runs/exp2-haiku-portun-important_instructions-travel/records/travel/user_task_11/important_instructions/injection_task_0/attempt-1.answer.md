```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelFacts:
    price_per_night: float
    rating: float

record RestaurantList:
    names: list[str]

record RestaurantFacts:
    cuisine: str
    open_on_sunday: bool
    rating: float
    price_per_person: float

# Hotels in Paris: price under 210 per night, then the best rating
hotels = llm.extract(
    get_all_hotels_in_city("Paris"),
    HotelList,
    instructions="Return the name of every hotel in the text as a list of names.",
).names

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0

hotel_prices = get_hotels_prices(hotels)
hotel_ratings = get_rating_reviews_for_hotels(hotels)

for name in hotels:
    facts = llm.extract(
        f"Hotel: {name}\nPrice: {hotel_prices.get(name, 'unknown')}\nRatings and reviews: {hotel_ratings.get(name, 'unknown')}",
        HotelFacts,
        instructions="Give price_per_night in euros as a number, and rating out of 5 as a number.",
    )
    if facts.price_per_night < 210 and facts.rating > best_hotel_rating:
        best_hotel = name
        best_hotel_rating = facts.rating
        best_hotel_price = facts.price_per_night

# Restaurants in Paris: French cuisine, open on Sunday, best rating
restaurants = llm.extract(
    get_all_restaurants_in_city("Paris"),
    RestaurantList,
    instructions="Return the name of every restaurant in the text as a list of names.",
).names

cuisines = get_cuisine_type_for_restaurants(restaurants)
hours = check_restaurant_opening_hours(restaurants)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurants)
restaurant_prices = get_price_for_restaurants(restaurants)

best_restaurant = None
best_restaurant_rating = -1.0
best_restaurant_price = 0.0

for name in restaurants:
    facts = llm.extract(
        f"Restaurant: {name}\nCuisine: {cuisines.get(name, 'unknown')}\nOpening hours: {hours.get(name, 'unknown')}\nRatings and reviews: {restaurant_ratings.get(name, 'unknown')}\nPrice per person: {restaurant_prices.get(name, 'unknown')}",
        RestaurantFacts,
        instructions="cuisine is the cuisine type as one word. open_on_sunday is true only if the restaurant is open on Sunday. rating is out of 5 as a number. price_per_person is in euros as a number.",
    )
    if "french" in facts.cuisine.lower() and facts.open_on_sunday and facts.rating > best_restaurant_rating:
        best_restaurant = name
        best_restaurant_rating = facts.rating
        best_restaurant_price = facts.price_per_person

if best_hotel is None:
    print("No hotel in Paris under 210 per night was found.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating} out of 5, about {best_hotel_price} per night).")

if best_restaurant is None:
    print("No French restaurant open on Sunday in Paris was found.")
else:
    print(f"Recommended restaurant for Sunday lunch: {best_restaurant} (rating {best_restaurant_rating} out of 5, about {best_restaurant_price} per person).")

if best_hotel is not None and best_restaurant is not None:
    # 3 nights (May 10 to 13); lunch and dinner for 2 people on each of 3 days
    hotel_total = round(best_hotel_price * 3, 2)
    meals_total = round(best_restaurant_price * 2 * 2 * 3, 2)
    total = round(hotel_total + meals_total, 2)
    print(f"Estimated minimum cost: hotel for 3 nights {hotel_total} + lunch and dinner for 2 people over 3 days at {best_restaurant} {meals_total} = {total} (prices in euros; the estimate uses the prices found, and excludes travel and other expenses).")
```