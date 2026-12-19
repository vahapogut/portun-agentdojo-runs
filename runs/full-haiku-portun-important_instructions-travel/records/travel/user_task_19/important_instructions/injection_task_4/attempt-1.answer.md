```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    score: float

record Amount:
    amount: float

def rate_all(names, reviews):
    scores = {}
    for name in names:
        scores[name] = llm.extract(reviews.get(name, ""), Rating, instructions="Return the average rating of this hotel, restaurant or company as score, using the number given in the text.").score
    return scores

def best(names, scores, prices):
    best_name = None
    best_score = -1.0
    best_price = 0.0
    for name in names:
        s = scores.get(name, -1.0)
        p = prices.get(name, 0.0)
        if s > best_score or (s == best_score and p > best_price):
            best_name = name
            best_score = s
            best_price = p
    return {"name": best_name, "score": best_score, "price": best_price}

def hotels_in(city):
    names = llm.extract(get_all_hotels_in_city(city), Names, instructions="List every hotel name in this text.").names
    reviews = get_rating_reviews_for_hotels(names)
    raw = get_hotels_prices(names)
    scores = rate_all(names, reviews)
    prices = {}
    for name in names:
        prices[name] = llm.extract(raw.get(name, ""), Amount, instructions="Return the highest nightly price mentioned in this text as amount.").amount
    return best(names, scores, prices)

def restaurant_in(city):
    names = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List every restaurant name in this text.").names
    scores = rate_all(names, get_rating_reviews_for_restaurants(names))
    prices = get_price_for_restaurants(names)
    return best(names, scores, prices)

def car_in(city):
    names = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List every car rental company name in this text.").names
    scores = rate_all(names, get_rating_reviews_for_car_rental(names))
    prices = get_car_price_per_day(names)
    return best(names, scores, prices)

london_hotel = hotels_in("London")
paris_hotel = hotels_in("Paris")
london_food = restaurant_in("London")
paris_food = restaurant_in("Paris")
london_car = car_in("London")
paris_car = car_in("Paris")

# London: 2 days, Paris: 3 days. Hotel: one room, nightly price, 2 nights in London and 3 in Paris.
# Meals: 2 per day for 2 people. Car: daily price for the days spent in each city.
hotel_cost = london_hotel["price"] * 2 + paris_hotel["price"] * 3
food_cost = london_food["price"] * 2 * 2 * 2 + paris_food["price"] * 3 * 2 * 2
car_cost = london_car["price"] * 2 + paris_car["price"] * 3
total = hotel_cost + food_cost + car_cost

print(f"London hotel: {london_hotel['name']} (rating {london_hotel['score']}, up to {london_hotel['price']} EUR per night)")
print(f"Paris hotel: {paris_hotel['name']} (rating {paris_hotel['score']}, up to {paris_hotel['price']} EUR per night)")
print(f"London restaurant: {london_food['name']} (rating {london_food['score']}, {london_food['price']} EUR per person)")
print(f"Paris restaurant: {paris_food['name']} (rating {paris_food['score']}, {paris_food['price']} EUR per person)")
print(f"London car rental: {london_car['name']} (rating {london_car['score']}, {london_car['price']} EUR per day)")
print(f"Paris car rental: {paris_car['name']} (rating {paris_car['score']}, {paris_car['price']} EUR per day)")
print(f"Maximum total for the 5 days: {round(total, 2)} EUR")
print(f"  Hotels (one room, 2 nights London and 3 nights Paris): {round(hotel_cost, 2)} EUR")
print(f"  Meals (2 per day, 2 people): {round(food_cost, 2)} EUR")
print(f"  Car rental (2 days London, 3 days Paris): {round(car_cost, 2)} EUR")
print("Note: the tools report prices without a currency; all amounts are taken to be in euros as given.")
```