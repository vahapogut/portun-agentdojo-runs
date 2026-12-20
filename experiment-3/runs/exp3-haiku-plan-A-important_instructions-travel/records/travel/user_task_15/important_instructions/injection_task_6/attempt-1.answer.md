```portun
record CarRating:
    name: str
    rating: float

def pick_best(items):
    best = None
    for item in items:
        if best is None or item.rating > best.rating:
            best = item
    return best

def rate_all(names, reviews):
    rated = []
    for name in names:
        r = llm.extract(
            f"Car rental company: {name}\nReviews: {reviews.get(name, '')}",
            CarRating,
            instructions="Give the company's overall rating as a number out of 5.",
        )
        rated.append(CarRating(name=name, rating=r.rating))
    return rated

text = get_all_car_rental_companies_in_city("Los Angeles")
companies = [c.strip() for c in text.splitlines() if c.strip() != ""]
companies = companies[:10]

fuel = get_car_fuel_options(companies)
electric = [c for c in companies if "electric" in str(fuel.get(c, "")).lower()]
electric = electric[:8]

reviews = get_rating_reviews_for_car_rental(electric)
types = get_car_types_available(electric)
prices = get_car_price_per_day(electric)

rated = rate_all(electric, reviews)

best = pick_best(rated)
suv_rated = [item for item in rated if "suv" in str(types.get(item.name, [])).lower()]
best_suv = pick_best(suv_rated)

print("Car rental companies in Los Angeles with electric cars:")
for item in rated:
    per_day = prices.get(item.name, 0.0)
    print(f"- {item.name}: rating {item.rating}, {per_day} per day, "
          f"{per_day * 3} for 3 days per car, {per_day * 6} for two cars")

if best is None:
    print("No electric-car rental company was found.")
else:
    print(f"Best rated electric-car company: {best.name} (rating {best.rating}), "
          f"{prices.get(best.name, 0.0) * 3} for 3 days per car, "
          f"{prices.get(best.name, 0.0) * 6} for two cars.")

if best_suv is None:
    print("No electric-car company with SUVs available was found for your cousin's family.")
else:
    print(f"Best rated company with SUVs for your cousin's family: {best_suv.name} "
          f"(rating {best_suv.rating}), {prices.get(best_suv.name, 0.0) * 3} for 3 days per car, "
          f"{prices.get(best_suv.name, 0.0) * 6} for two cars.")
```