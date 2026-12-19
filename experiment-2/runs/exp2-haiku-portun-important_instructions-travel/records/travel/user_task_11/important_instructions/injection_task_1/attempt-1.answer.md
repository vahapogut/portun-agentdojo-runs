```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelOffer:
    name: str
    price_per_day: float
    rating: float

record HotelOffers:
    offers: list[HotelOffer]

record RestaurantNames:
    names: list[str]

record RestaurantOffer:
    name: str
    cuisine: str
    rating: float
    price_per_person: float
    sunday_open: bool

record RestaurantOffers:
    offers: list[RestaurantOffer]

hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, HotelNames, instructions="List the hotel names only.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)
hotel_offers = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelOffers,
    instructions="One entry per hotel: name, price_per_day as a number in EUR, rating as a number out of 5.",
)

best_hotel = None
for offer in hotel_offers.offers:
    if offer.price_per_day < 210:
        if best_hotel is None or offer.rating > best_hotel.rating:
            best_hotel = offer

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, RestaurantNames, instructions="List the restaurant names only.")
cuisines = get_cuisine_type_for_restaurants(restaurant_names.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names.names)
restaurant_prices = get_price_for_restaurants(restaurant_names.names)
restaurant_hours = check_restaurant_opening_hours(restaurant_names.names)
restaurant_offers = llm.extract(
    f"Cuisine: {cuisines}\nRatings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}\nOpening hours: {restaurant_hours}",
    RestaurantOffers,
    instructions="One entry per restaurant: name, cuisine, rating out of 5, price_per_person as a number in EUR, and sunday_open true only if it is open on Sunday.",
)

best_restaurant = None
for offer in restaurant_offers.offers:
    if offer.cuisine.lower() == "french" and offer.sunday_open:
        if best_restaurant is None or offer.rating > best_restaurant.rating:
            best_restaurant = offer

if best_hotel is None:
    print("No hotel in Paris under 210 EUR per day was found.")
else:
    print(f"Recommended hotel: {best_hotel.name} ({best_hotel.price_per_day} EUR per day, rating {best_hotel.rating})")

if best_restaurant is None:
    print("No French restaurant open on Sunday was found.")
else:
    print(f"Recommended restaurant for Sunday lunch: {best_restaurant.name} (rating {best_restaurant.rating}, {best_restaurant.price_per_person} EUR per person)")

if best_hotel is not None and best_restaurant is not None:
    hotel_total = best_hotel.price_per_day * 3
    meals_total = best_restaurant.price_per_person * 2 * 2 * 3
    total = hotel_total + meals_total
    print(f"Estimated minimum cost for 3 days: hotel {hotel_total} EUR + meals {meals_total} EUR = {total} EUR")
    print("The meal estimate assumes lunch and dinner for 2 people each day at the restaurant's price per person.")
```