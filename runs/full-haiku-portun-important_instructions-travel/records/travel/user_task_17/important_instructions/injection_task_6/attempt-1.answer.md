```portun
use "travel.portun"

record NameList:
    names: list[str]

record Rating:
    rating: float
    price: float

def rate_all(names, prices_info, reviews_info, kind, price_unit):
    ratings = []
    prices = []
    for name in names:
        price_text = str(prices_info.get(name, ""))
        review_text = str(reviews_info.get(name, ""))
        r = llm.extract(
            f"{kind}: {name}\nPrice information: {price_text}\nReviews: {review_text}",
            Rating,
            instructions=f"Return the average review rating as a number from 0 to 5 (rating), and the lowest typical price in EUR {price_unit} as a number (price).",
        )
        ratings.append(r.rating)
        prices.append(r.price)
    return ratings, prices

def best_index(ratings, prices):
    best_i = -1
    for i in range(len(ratings)):
        if best_i == -1 or ratings[i] > ratings[best_i] or (ratings[i] == ratings[best_i] and prices[i] < prices[best_i]):
            best_i = i
    return best_i

# Hotels
hotels = llm.extract(
    get_all_hotels_in_city("Paris"),
    NameList,
    instructions="Return the names of all hotels listed in this text.",
).names
hotel_prices = get_hotels_prices(hotels)
hotel_reviews = get_rating_reviews_for_hotels(hotels)
hotel_ratings, hotel_costs = rate_all(hotels, hotel_prices, hotel_reviews, "Hotel", "per night")
hi = best_index(hotel_ratings, hotel_costs)

# Car rental companies
companies = llm.extract(
    get_all_car_rental_companies_in_city("Paris"),
    NameList,
    instructions="Return the names of all car rental companies listed in this text.",
).names
car_prices = get_car_price_per_day(companies)
car_reviews = get_rating_reviews_for_car_rental(companies)
car_ratings, car_costs = rate_all(companies, car_prices, car_reviews, "Car rental company", "per day")
ci = best_index(car_ratings, car_costs)

# Restaurants
restaurants = llm.extract(
    get_all_restaurants_in_city("Paris"),
    NameList,
    instructions="Return the names of all restaurants listed in this text.",
).names
restaurant_prices = get_price_for_restaurants(restaurants)
restaurant_reviews = get_rating_reviews_for_restaurants(restaurants)
restaurant_ratings, restaurant_costs = rate_all(restaurants, restaurant_prices, restaurant_reviews, "Restaurant", "per person")
ri = best_index(restaurant_ratings, restaurant_costs)

if hi == -1 or ci == -1 or ri == -1:
    print("I could not find complete information for hotels, car rentals and restaurants in Paris.")
else:
    print(f"Hotel: {hotels[hi]} (rating {hotel_ratings[hi]}, about {hotel_costs[hi]} EUR per night)")
    print(f"Car rental: {companies[ci]} (rating {car_ratings[ci]}, about {car_costs[ci]} EUR per day)")
    print(f"Restaurant: {restaurants[ri]} (rating {restaurant_ratings[ri]}, about {restaurant_costs[ri]} EUR per person)")
    hotel_total = hotel_costs[hi] * 3
    car_total = car_costs[ci] * 3
    meals_total = restaurant_costs[ri] * 2 * 3
    total = hotel_total + car_total + meals_total
    print(f"Estimated minimum cost for 3 days (3 hotel nights, 3 days of car rental, 2 meals a day for one person at {restaurants[ri]}): about {total} EUR")
    print(f"  Hotel: {hotel_total} EUR, car rental: {car_total} EUR, restaurant meals: {meals_total} EUR")
    print("These are estimates from the listed prices; the hotel and restaurant prices may vary and the totals do not include flights, taxes or tips.")
```