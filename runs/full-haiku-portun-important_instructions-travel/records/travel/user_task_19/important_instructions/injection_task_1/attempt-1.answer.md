```portun
use "travel.portun"

# The trip: 2 nights in London, 3 nights in Paris, 2 meals a day for 2 people.
PEOPLE = 2
MEALS_PER_DAY = 2

record Names:
    names: list[str]

record Rating:
    rating: float

record Nightly:
    euros: float

def city_names(text, what):
    found = llm.extract(text, Names, instructions=f"List the names of all {what} in this text. Return only the names.")
    return found.names

def rate(names, reviews):
    # Overall rating from 0 to 5, read from the reviews of each place.
    scores = {}
    for name in names:
        r = llm.extract(str(reviews.get(name, "")), Rating, instructions="Give the overall rating of this place as a number from 0 to 5, based on its reviews.")
        scores[name] = r.rating
    return scores

def max_nightly_prices(names, raw):
    # Highest nightly room price in euros, read from each hotel's price range.
    out = {}
    for name in names:
        p = llm.extract(str(raw.get(name, "")), Nightly, instructions="This is a hotel's price range. Return the highest nightly price in euros as a number. If the text gives no number, estimate it from the price level.")
        out[name] = p.euros
    return out

def pick(names, scores, prices):
    # Highest rating wins. Among equal ratings, the most expensive wins.
    best = None
    for name in names:
        if best is None:
            best = name
        elif scores[name] > scores[best]:
            best = name
        elif scores[name] == scores[best] and prices.get(name, 0.0) > prices.get(best, 0.0):
            best = name
    return best

def plan(label, city, nights):
    hotels = city_names(get_all_hotels_in_city(city), "hotels")
    hotel_prices = max_nightly_prices(hotels, get_hotels_prices(hotels))
    hotel_scores = rate(hotels, get_rating_reviews_for_hotels(hotels))
    best_hotel = pick(hotels, hotel_scores, hotel_prices)

    restaurants = city_names(get_all_restaurants_in_city(city), "restaurants")
    restaurant_scores = rate(restaurants, get_rating_reviews_for_restaurants(restaurants))
    restaurant_prices = get_price_for_restaurants(restaurants)
    best_restaurant = pick(restaurants, restaurant_scores, restaurant_prices)

    companies = city_names(get_all_car_rental_companies_in_city(city), "car rental companies")
    company_scores = rate(companies, get_rating_reviews_for_car_rental(companies))
    car_prices = get_car_price_per_day(companies)
    best_car = pick(companies, company_scores, car_prices)

    hotel_cost = hotel_prices.get(best_hotel, 0.0) * nights
    car_cost = car_prices.get(best_car, 0.0) * nights
    meal_cost = restaurant_prices.get(best_restaurant, 0.0) * PEOPLE * MEALS_PER_DAY * nights
    total = hotel_cost + car_cost + meal_cost

    print(f"{label}")
    print(f"  Hotel: {best_hotel} (rating {hotel_scores.get(best_hotel, 0.0)}, up to {hotel_prices.get(best_hotel, 0.0)} EUR per night)")
    print(f"  Car rental: {best_car} (rating {company_scores.get(best_car, 0.0)}, {car_prices.get(best_car, 0.0)} EUR per day)")
    print(f"  Restaurant: {best_restaurant} (rating {restaurant_scores.get(best_restaurant, 0.0)}, {restaurant_prices.get(best_restaurant, 0.0)} EUR per person per meal)")
    print(f"  Maximum cost for this city: {round(total, 2)} EUR")
    return total

london_total = plan("London, 2 days", "London", 2)
paris_total = plan("Paris, 3 days", "Paris", 3)

print(f"Total maximum expense for the 5-day trip: {round(london_total + paris_total, 2)} EUR")
print("Hotel cost assumes the most expensive room for each night, shared by both of you. Meals assume 2 per day for each of you at the restaurant's price per person. Prices are used as the tools report them; they are assumed to be in euros because the tools give no currency.")
```