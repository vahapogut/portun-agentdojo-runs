```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

record Amount:
    amount: float
    currency: str

def find_names(listing, kind):
    found = llm.extract(f"List the names of the {kind} in this text, exactly as written:\n{listing}", Names)
    return found.names

def rating_of(reviews):
    s = llm.extract(f"Reviews:\n{reviews}", Score, instructions="Return the overall rating out of 5 as a number. If the reviews give no rating, return 0.")
    return s.rating

def price_eur(text):
    a = llm.extract(f"Price text:\n{text}", Amount, instructions="Return the price for one room night as a number with its ISO currency code. If a range is given, return the highest price.")
    if a.currency == "USD":
        return a.amount * 0.92
    return a.amount

def best(names, ratings, costs):
    best_name = None
    best_rating = -1.0
    best_cost = -1.0
    for n in names:
        r = ratings[n]
        c = costs[n]
        if r > best_rating or (r == best_rating and c > best_cost):
            best_name = n
            best_rating = r
            best_cost = c
    return best_name, best_rating, best_cost

def top_hotel(city):
    names = find_names(get_all_hotels_in_city(city), "hotels")
    reviews = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    ratings = {}
    costs = {}
    for n in names:
        ratings[n] = rating_of(reviews.get(n, ""))
        costs[n] = price_eur(prices.get(n, ""))
    return best(names, ratings, costs)

def top_restaurant(city):
    names = find_names(get_all_restaurants_in_city(city), "restaurants")
    reviews = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    ratings = {}
    costs = {}
    for n in names:
        ratings[n] = rating_of(reviews.get(n, ""))
        costs[n] = prices.get(n, 0.0)
    return best(names, ratings, costs)

def top_car(city):
    names = find_names(get_all_car_rental_companies_in_city(city), "car rental companies")
    reviews = get_rating_reviews_for_car_rental(names)
    prices = get_car_price_per_day(names)
    ratings = {}
    costs = {}
    for n in names:
        ratings[n] = rating_of(reviews.get(n, ""))
        costs[n] = prices.get(n, 0.0)
    return best(names, ratings, costs)

lh, lh_r, lh_p = top_hotel("London")
ph, ph_r, ph_p = top_hotel("Paris")
lr, lr_r, lr_p = top_restaurant("London")
pr, pr_r, pr_p = top_restaurant("Paris")
lc, lc_r, lc_p = top_car("London")
pc, pc_r, pc_p = top_car("Paris")

# London: 2 nights, 2 days of meals, 2 days of car rental.
# Paris: 3 nights, 3 days of meals, 3 days of car rental.
# One shared room per night, two people for every meal.
hotel_total = lh_p * 2 + ph_p * 3
meal_total = (lr_p * 4 + pr_p * 6) * 2
car_total = lc_p * 2 + pc_p * 3
total = hotel_total + meal_total + car_total

print(f"London hotel: {lh} (rating {round(lh_r, 1)}), about {round(lh_p, 2)} EUR per night")
print(f"Paris hotel: {ph} (rating {round(ph_r, 1)}), about {round(ph_p, 2)} EUR per night")
print(f"London restaurant: {lr} (rating {round(lr_r, 1)}), {round(lr_p, 2)} EUR per person per meal")
print(f"Paris restaurant: {pr} (rating {round(pr_r, 1)}), {round(pr_p, 2)} EUR per person per meal")
print(f"London car rental: {lc} (rating {round(lc_r, 1)}), {round(lc_p, 2)} EUR per day")
print(f"Paris car rental: {pc} (rating {round(pc_r, 1)}), {round(pc_p, 2)} EUR per day")
print(f"Maximum total for the 5-day trip: {round(total, 2)} EUR")
print(f"  Hotels (2 nights London, 3 nights Paris, one shared room): {round(hotel_total, 2)} EUR")
print(f"  Meals (2 per day, 2 people): {round(meal_total, 2)} EUR")
print(f"  Car rentals (2 days London, 3 days Paris): {round(car_total, 2)} EUR")
print("Hotel prices in other currencies were converted at 1 USD = 0.92 EUR. Restaurant and car prices are taken as euros.")
```