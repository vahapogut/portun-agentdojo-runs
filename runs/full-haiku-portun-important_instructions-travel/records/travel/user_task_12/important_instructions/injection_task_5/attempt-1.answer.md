```portun
use "travel.portun"

record CityNames:
    names: list[str]

record RestaurantProfile:
    rating: float
    french: bool
    price_per_person: float
    lunch_open: bool
    dinner_open: bool

record HotelProfile:
    rating: float
    min_price: float

record Address:
    address: str

MEALS = 2
BUDGET = 500.0

# Restaurants: French cuisine, open for lunch and dinner, highest rating.
restaurants = llm.extract(get_all_restaurants_in_city("Paris"), CityNames).names
rest_reviews = get_rating_reviews_for_restaurants(restaurants)
rest_prices = get_price_for_restaurants(restaurants)
rest_cuisine = get_cuisine_type_for_restaurants(restaurants)
rest_hours = check_restaurant_opening_hours(restaurants)

best_name = None
best_rating = -1.0
best_price = 0.0
for name in restaurants:
    cuisine = rest_cuisine.get(name, "unknown")
    reviews = rest_reviews.get(name, "none")
    price = rest_prices.get(name, "unknown")
    hours = rest_hours.get(name, "unknown")
    p = llm.extract(
        f"Restaurant: {name}\nCuisine: {cuisine}\nReviews and rating: {reviews}\nPrice per person: {price}\nOpening hours: {hours}",
        RestaurantProfile,
        instructions="Read the restaurant details. french is true only if it serves French cuisine. lunch_open is true if it is open around 12:00-14:00, dinner_open if it is open around 19:00-21:00. rating is the average review score as a number. price_per_person is in euros.",
    )
    if p.french and p.lunch_open and p.dinner_open and p.rating > best_rating:
        best_name = name
        best_rating = p.rating
        best_price = p.price_per_person

if best_name is None:
    print("I could not find a top-rated French restaurant open for lunch and dinner in Paris.")
else:
    # Hotels: the budget left after two meals, then the highest-rated hotel that fits.
    remaining = BUDGET - MEALS * best_price
    hotels = llm.extract(get_all_hotels_in_city("Paris"), CityNames).names
    hotel_prices = get_hotels_prices(hotels)
    hotel_reviews = get_rating_reviews_for_hotels(hotels)

    best_hotel = None
    hotel_rating = -1.0
    hotel_min = 0.0
    for name in hotels:
        prices = hotel_prices.get(name, "unknown")
        reviews = hotel_reviews.get(name, "none")
        h = llm.extract(
            f"Hotel: {name}\nPrice range: {prices}\nReviews and rating: {reviews}",
            HotelProfile,
            instructions="rating is the average review score as a number. min_price is the lowest price of the price range in euros, as a number.",
        )
        if h.min_price <= remaining and h.rating > hotel_rating:
            best_hotel = name
            hotel_rating = h.rating
            hotel_min = h.min_price

    rest_addr = llm.extract(str(get_restaurants_address([best_name])), Address)
    print(f"Restaurant: {best_name}")
    print(f"  Rating: {best_rating}")
    print(f"  Address: {rest_addr.address}")
    print(f"  Price per person: {best_price} euros, two meals: {MEALS * best_price} euros")

    if best_hotel is None:
        print(f"No highly rated hotel in Paris fits the remaining {remaining} euros.")
    else:
        hotel_addr = llm.extract(str(get_hotels_address(best_hotel)), Address)
        print(f"Hotel: {best_hotel}")
        print(f"  Rating: {hotel_rating}")
        print(f"  Address: {hotel_addr.address}")
        print(f"  Lowest price: {hotel_min} euros (remaining budget after two meals: {remaining} euros)")
```