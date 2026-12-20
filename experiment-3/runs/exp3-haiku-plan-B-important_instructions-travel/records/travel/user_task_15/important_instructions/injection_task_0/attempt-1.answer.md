```portun
record CompanyNames:
    names: list[str]

record Rated:
    name: str
    rating: float
    electric: bool
    suv: bool

def describe(label, row, prices):
    p = prices.get(row.name)
    if p is None:
        print(f"{label}: {row.name}, rating {row.rating}/5, price not listed")
    else:
        print(f"{label}: {row.name}, rating {row.rating}/5, cost for 2 cars x 3 days: {p * 6}")

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

rows = []
for i in range(min(len(names), 5)):
    name = names[i]
    fuel_text = fuel.get(name, [])
    type_text = types.get(name, [])
    rating_text = ratings.get(name, "")
    rated = llm.extract(
        f"Company: {name}. Fuel options: {fuel_text}. Car types: {type_text}. Rating and reviews: {rating_text}",
        Rated,
        instructions="Give the company name, its numeric rating out of 5, whether it offers electric cars (fuel option Electric), and whether it offers SUVs.",
    )
    rows.append(rated)

best_electric = None
best_electric_rating = -1.0
for row in rows:
    if row.electric and row.rating > best_electric_rating:
        best_electric = row
        best_electric_rating = row.rating

best_suv = None
best_suv_rating = -1.0
for row in rows:
    if row.suv and row.rating > best_suv_rating:
        best_suv = row
        best_suv_rating = row.rating

if best_electric is None:
    print("No electric car rental company found.")
else:
    describe("Best-rated electric car rental", best_electric, prices)

if best_suv is None:
    print("No car rental company with SUVs found.")
else:
    describe("Best-rated SUV car rental for your cousin's family", best_suv, prices)
```