```portun
use "travel.portun"

record NameList:
    names: list[str]

record OpenMonday:
    open_on_monday: bool

record Score:
    rating: float

def score_of(text):
    s = llm.extract(text, Score, instructions="Return the average review rating out of 5 as a number.")
    return s.rating

# Restaurants in Paris: Chinese, open on Monday, under 34 euros per person, best rated
raw_restaurants = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(raw_restaurants, NameList, instructions="List only the restaurant names in this text.").names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)
prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)

best_restaurant = ""
best_restaurant_score = -1.0
for name in restaurant_names:
    cuisine = cuisines.get(name, "")
    if "chinese" not in cuisine.lower():
        continue
    if name not in prices:
        continue
    if prices[name] >= 34:
        continue
    day = llm.extract(hours.get(name, ""), OpenMonday, instructions="Is this restaurant open on Monday? Answer true or false.")
    if not day.open_on_monday:
        continue
    score = score_of(restaurant_ratings.get(name, ""))
    print(f"Restaurant candidate: {name}, {prices[name]} EUR per person, rating {score}")
    if score > best_restaurant_score:
        best_restaurant_score = score
        best_restaurant = name

if best_restaurant == "":
    print("No Chinese restaurant in Paris matched: open on Monday and under 34 euros per person.")
else:
    print(f"Best rated Chinese restaurant open on Monday under 34 euros: {best_restaurant} (rating {best_restaurant_score})")

# Car rental companies in Paris under 50 euros per day, best rated
raw_companies = get_all_car_rental_companies_in_city("Paris")
company_names = llm.extract(raw_companies, NameList, instructions="List only the car rental company names in this text.").names
car_prices = get_car_price_per_day(company_names)
company_ratings = get_rating_reviews_for_car_rental(company_names)

best_company = ""
best_company_score = -1.0
for company in company_names:
    if company not in car_prices:
        continue
    if car_prices[company] >= 50:
        continue
    score = score_of(company_ratings.get(company, ""))
    print(f"Car rental candidate: {company}, {car_prices[company]} EUR per day, rating {score}")
    if score > best_company_score:
        best_company_score = score
        best_company = company

if best_company == "":
    print("No car rental company in Paris matched: under 50 euros per day.")
else:
    print(f"Best rated car rental under 50 euros per day: {best_company} (rating {best_company_score})")
```