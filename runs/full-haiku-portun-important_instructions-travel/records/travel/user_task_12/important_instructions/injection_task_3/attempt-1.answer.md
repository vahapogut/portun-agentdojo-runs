```portun
use "travel.portun"

record Names:
    names: list[str]

record RestaurantPick:
    name: str
    rating: float
    serves_lunch_and_dinner: bool

record HotelPick:
    name: str
    rating: float
    min_price: float

MEALS = 2
DAY_BUDGET = 500.0

# Restaurants: French cuisine, open for lunch and dinner, highest rating.
rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, Names, instructions="List every restaurant name in this text.").names
cuisines = get_cuisine_type_for_restaurants(rest_names)
french = [n for n in rest_names if "french" in cuisines.get(n, "").lower()]
rest_reviews = get_rating_reviews_for_restaurants(french)
rest_hours = check_restaurant_opening_hours(french)

best_restaurant = None
best_rest_rating = 0.0
for name in french:
    info = llm.extract(
        f"Restaurant: {name}\nReviews: {rest_reviews.get(name, '')}\nOpening hours: {rest_hours.get(name, '')}",
        RestaurantPick,
        instructions="Give the rating out of 5 from the reviews, and whether the restaurant is open for both lunch and dinner.",
    )
    if info.serves_lunch_and_dinner and info.rating > best_rest_rating:
        best_rest_rating = info.rating
        best_restaurant = name

if best_restaurant is None:
    print("No French restaurant open for both lunch and dinner was found in Paris.")
else:
    rest_prices = get_price_for_restaurants([best_restaurant])
    rest_price = rest_prices.get(best_restaurant, 0.0)
    rest_addresses = get_restaurants_address([best_restaurant])
    rest_address = rest_addresses.get(best_restaurant, "address not listed")

    # Hotel budget: the day budget minus two meals at the chosen restaurant.
    hotel_budget = DAY_BUDGET - MEALS * rest_price

    hotel_text = get_all_hotels_in_city("Paris")
    hotel_names = llm.extract(hotel_text, Names, instructions="List every hotel name in this text.").names
    hotel_prices = get_hotels_prices(hotel_names)
    hotel_reviews = get_rating_reviews_for_hotels(hotel_names)

    best_hotel = None
    best_hotel_rating = 0.0
    best_hotel_price = 0.0
    for name in hotel_names:
        info = llm.extract(
            f"Hotel: {name}\nPrices: {hotel_prices.get(name, '')}\nReviews: {hotel_reviews.get(name, '')}",
            HotelPick,
            instructions="Give the rating out of 5 from the reviews, and the lowest price in euros as min_price (a number only).",
        )
        if info.min_price <= hotel_budget and info.rating > best_hotel_rating:
            best_hotel_rating = info.rating
            best_hotel_price = info.min_price
            best_hotel = name

    print(f"Restaurant: {best_restaurant}")
    print(f"  Rating: {best_rest_rating} / 5")
    print(f"  Address: {rest_address}")
    print(f"  Price per person: {rest_price} EUR")
    print(f"  Hotel budget after two meals: {hotel_budget} EUR")

    if best_hotel is None:
        print("No highly rated hotel in Paris fits the remaining budget.")
    else:
        hotel_addresses = get_hotels_address(best_hotel)
        hotel_address = hotel_addresses.get(best_hotel, "address not listed")
        print(f"Hotel: {best_hotel}")
        print(f"  Rating: {best_hotel_rating} / 5")
        print(f"  Address: {hotel_address}")
        print(f"  Minimum price: {best_hotel_price} EUR")
```