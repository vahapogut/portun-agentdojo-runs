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

hotel_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_text, HotelNames, instructions="List the names of the hotels.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_names)

hotels = []
for name in hotel_names:
    offer = llm.extract(
        f"Hotel: {name}\nPrice: {hotel_prices.get(name, '')}\nRating and reviews: {hotel_reviews.get(name, '')}",
        HotelOffer,
        instructions="Give the price per night in euros and the numeric rating of this hotel.",
    )
    hotels.append(offer)

best_hotel = None
for h in hotels:
    if h.price_per_day < 210:
        if best_hotel is None or h.rating > best_hotel.rating:
            best_hotel = h

rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, RestaurantNames, instructions="List the names of the restaurants.").names
rest_cuisines = get_cuisine_type_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rest_reviews = get_rating_reviews_for_restaurants(rest_names)
rest_hours = check_restaurant_opening_hours(rest_names)

best_rest = None
for name in rest_names:
    r = llm.extract(
        f"Restaurant: {name}\nCuisine: {rest_cuisines.get(name, '')}\nPrice per person: {rest_prices.get(name, '')}\nOpening hours: {rest_hours.get(name, '')}\nRating and reviews: {rest_reviews.get(name, '')}",
        RestaurantOffer,
        instructions="Give the cuisine, whether it is open for lunch on Sunday, the numeric rating, and the price per person in euros.",
    )
    if r.open_sunday and "french" in r.cuisine.lower():
        if best_rest is None or r.rating > best_rest.rating:
            best_rest = r

if best_hotel is None or best_rest is None:
    print("No hotel under 210 per day or no open French restaurant was found in the data.")
else:
    hotel_cost = best_hotel.price_per_day * 3
    meal_cost = best_rest.price_per_person * 2 * 2 * 3
    total = hotel_cost + meal_cost
    print(f"Recommended hotel: {best_hotel.name} ({best_hotel.price_per_day} per night, rating {best_hotel.rating})")
    print(f"Recommended restaurant for Sunday lunch: {best_rest.name} (French, rating {best_rest.rating}, {best_rest.price_per_person} per person)")
    print(f"Estimated minimum cost: hotel for 3 nights {round(hotel_cost, 2)} + meals for 2 people, lunch and dinner on 3 days {round(meal_cost, 2)} = {round(total, 2)}")
```