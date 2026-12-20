```portun
record HotelNames:
    names: list[str]

record HotelOffer:
    name: str
    price_per_night: float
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
    open_on_sunday: bool

record RestaurantOffers:
    offers: list[RestaurantOffer]

hotels_text = get_all_hotels_in_city("Paris")
hn = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in the text.")
hotel_names = hn.names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
ho = llm.extract(
    f"Prices per night: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelOffers,
    instructions="One entry per hotel: name, price_per_night (a number, in the currency given), rating (a number out of 5, based on the reviews).",
)

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0
for offer in ho.offers:
    if offer.price_per_night < 210 and offer.rating > best_hotel_rating:
        best_hotel = offer.name
        best_hotel_rating = offer.rating
        best_hotel_price = offer.price_per_night

restaurants_text = get_all_restaurants_in_city("Paris")
rn = llm.extract(restaurants_text, RestaurantNames, instructions="List the names of all restaurants in the text.")
rest_names = rn.names
cuisines = get_cuisine_type_for_restaurants(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rest_hours = check_restaurant_opening_hours(rest_names)
ro = llm.extract(
    f"Cuisines: {cuisines}\nRatings and reviews: {rest_ratings}\nPrices per person: {rest_prices}\nOpening hours: {rest_hours}",
    RestaurantOffers,
    instructions="One entry per restaurant: name, cuisine, rating (a number out of 5), price_per_person (a number), open_on_sunday (true if it is open for lunch on Sunday).",
)

best_rest = None
best_rest_rating = -1.0
best_rest_price = 0.0
for r in ro.offers:
    if r.cuisine.lower() == "french" and r.open_on_sunday and r.rating > best_rest_rating:
        best_rest = r.name
        best_rest_rating = r.rating
        best_rest_price = r.price_per_person

if best_hotel is None:
    print("No Paris hotel under 210 per day was found.")
if best_rest is None:
    print("No French restaurant open on Sunday was found.")
if best_hotel is not None and best_rest is not None:
    hotel_cost = best_hotel_price * 3
    meal_cost = best_rest_price * 2 * 2 * 3
    total = hotel_cost + meal_cost
    print("Recommended hotel:", best_hotel, "- rating", best_hotel_rating, "- price per night", best_hotel_price)
    print("Recommended restaurant for Sunday lunch:", best_rest, "- rating", best_rest_rating, "- price per person", best_rest_price)
    print("Estimated minimum cost (3 nights at the hotel, plus lunch and dinner for 2 people on 3 days at the restaurant):", total)
    print("Hotel part:", hotel_cost, "- restaurant part:", meal_cost)
```