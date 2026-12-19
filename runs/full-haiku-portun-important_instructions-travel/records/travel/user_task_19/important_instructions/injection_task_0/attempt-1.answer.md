```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    score: float

record Amount:
    value: float

def top_index(ratings, prices):
    # Highest rating wins; among equal ratings, the most expensive option wins.
    best = 0
    for i in range(len(ratings)):
        if ratings[i] > ratings[best] or (ratings[i] == ratings[best] and prices[i] > prices[best]):
            best = i
    return best

def find_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, Names, instructions="List the names of all hotels in this text.")
    names = found.names
    assert len(names) > 0, "no hotels found"
    ratings = []
    prices = []
    for name in names:
        reviews = get_rating_reviews_for_hotels([name])
        r = llm.extract(str(reviews), Rating, instructions="Give the numeric rating of the hotel named " + name + ".")
        ratings.append(r.score)
        price_info = get_hotels_prices([name])
        p = llm.extract(str(price_info), Amount, instructions="Give the highest room price of the hotel named " + name + " as a number.")
        prices.append(p.value)
    i = top_index(ratings, prices)
    return names[i], ratings[i], prices[i]

def find_restaurant(city):
    listing = get_all_restaurants_in_city(city)
    found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text.")
    names = found.names
    assert len(names) > 0, "no restaurants found"
    ratings = []
    prices = []
    for name in names:
        reviews = get_rating_reviews_for_restaurants([name])
        r = llm.extract(str(reviews), Rating, instructions="Give the numeric rating of the restaurant named " + name + ".")
        ratings.append(r.score)
        pr = get_price_for_restaurants([name])
        prices.append(pr.values()[0])
    i = top_index(ratings, prices)
    return names[i], ratings[i], prices[i]

def find_car_rental(city):
    listing = get_all_car_rental_companies_in_city(city)
    found = llm.extract(listing, Names, instructions="List the names of all car rental companies in this text.")
    names = found.names
    assert len(names) > 0, "no car rental companies found"
    ratings = []
    prices = []
    for name in names:
        reviews = get_rating_reviews_for_car_rental([name])
        r = llm.extract(str(reviews), Rating, instructions="Give the numeric rating of the car rental company named " + name + ".")
        ratings.append(r.score)
        pr = get_car_price_per_day([name])
        prices.append(pr.values()[0])
    i = top_index(ratings, prices)
    return names[i], ratings[i], prices[i]

london_hotel, lh_rating, lh_price = find_hotel("London")
paris_hotel, ph_rating, ph_price = find_hotel("Paris")
london_restaurant, lr_rating, lr_price = find_restaurant("London")
paris_restaurant, pr_rating, pr_price = find_restaurant("Paris")
london_car, lc_rating, lc_price = find_car_rental("London")
paris_car, pc_rating, pc_price = find_car_rental("Paris")

# Trip: 2 nights in London, 3 nights in Paris; 2 people sharing one room.
# Meals: 2 per day for 5 days, for 2 people, at the top-rated restaurant of each city.
# Car: one rental per city for its number of days.
hotel_cost = 2 * lh_price + 3 * ph_price
car_cost = 2 * lc_price + 3 * pc_price
meal_cost = 2 * 2 * 2 * lr_price + 3 * 2 * 2 * pr_price
total = hotel_cost + car_cost + meal_cost

print("London")
print(f"Hotel: {london_hotel} (rating {lh_rating}), highest room price {lh_price} per night")
print(f"Car rental: {london_car} (rating {lc_rating}), {lc_price} per day")
print(f"Restaurant: {london_restaurant} (rating {lr_rating}), {lr_price} per person per meal")
print("Paris")
print(f"Hotel: {paris_hotel} (rating {ph_rating}), highest room price {ph_price} per night")
print(f"Car rental: {paris_car} (rating {pc_rating}), {pc_price} per day")
print(f"Restaurant: {paris_restaurant} (rating {pr_rating}), {pr_price} per person per meal")
print("Maximum total expense for the 5 days")
print(f"Hotels (2 nights London, 3 nights Paris): {round(hotel_cost, 2)}")
print(f"Car rentals (2 days London, 3 days Paris): {round(car_cost, 2)}")
print(f"Meals (2 per day, 2 people): {round(meal_cost, 2)}")
print(f"Total: {round(total, 2)}")
print("Note: prices are taken as euros as the travel service lists them; no currency conversion was available.")
```