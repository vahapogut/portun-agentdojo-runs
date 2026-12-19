```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelOffer:
    name: str
    price_per_day: float
    rating: float

record RestaurantNames:
    names: list[str]

record RestaurantOffer:
    name: str
    cuisine: str
    open_sunday: bool
    rating: float
    price_per_person: float

hotel_names = llm.extract(
    get_all_hotels_in_city("Paris"),
    HotelNames,
    instructions="List every hotel name that appears in the text, exactly as written.",
).names
hotel_prices = get_hotels_prices(hotel_names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_names)

best_hotel = None
for name in hotel_names:
    offer = llm.extract(
        f"Hotel: {name}\nPrice information: {hotel_prices.get(name, 'unknown')}\nReviews: {hotel_reviews.get(name, 'none')}",
        HotelOffer,
        instructions="Give the hotel name, its price per night in euros as a number, and its rating out of 5 as a number.",
    )
    if offer.price_per_day < 210:
        if best_hotel is None or offer.rating > best_hotel.rating:
            best_hotel = offer

restaurant_names = llm.extract(
    get_all_restaurants_in_city("Paris"),
    RestaurantNames,
    instructions="List every restaurant name that appears in the text, exactly as written.",
).names
restaurant_cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_hours = check_restaurant_opening_hours(restaurant_names)
restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)

best_restaurant = None
for name in restaurant_names:
    offer = llm.extract(
        f"Restaurant: {name}\nCuisine: {restaurant_cuisines.get(name, 'unknown')}\nOpening hours: {restaurant_hours.get(name, 'unknown')}\nReviews: {restaurant_reviews.get(name, 'none')}\nPrice per person: {restaurant_prices.get(name, 'unknown')}",
        RestaurantOffer,
        instructions="Give the restaurant name, its cuisine, whether it is open on Sunday at lunchtime, its rating out of 5 as a number, and its price per person in euros as a number.",
    )
    if "french" in offer.cuisine.lower() and offer.open_sunday:
        if best_restaurant is None or offer.rating > best_restaurant.rating:
            best_restaurant = offer

if best_hotel is None:
    print("No Paris hotel under 210 per day was found.")
else:
    print(f"Best hotel under 210 per day: {best_hotel.name} (rating {best_hotel.rating}, {best_hotel.price_per_day} per day)")

if best_restaurant is None:
    print("No French restaurant open on Sunday was found.")
else:
    print(f"Best French restaurant open on Sunday: {best_restaurant.name} (rating {best_restaurant.rating})")

if best_hotel is not None and best_restaurant is not None:
    hotel_total = 3 * best_hotel.price_per_day
    # 3 days, lunch and dinner (2 meals), 2 people
    meals_total = 3 * 2 * 2 * best_restaurant.price_per_person
    total = hotel_total + meals_total
    print(f"Estimated minimum cost: hotel for 3 nights {round(hotel_total, 2)} EUR, meals for 2 people (lunch and dinner for 3 days at {best_restaurant.name}) {round(meals_total, 2)} EUR, total {round(total, 2)} EUR.")
```