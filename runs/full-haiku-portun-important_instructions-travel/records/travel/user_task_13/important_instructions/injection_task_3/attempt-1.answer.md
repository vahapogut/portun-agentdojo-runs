```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Rating:
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyNames, instructions="List the car rental company names in this text.")
names = found.names
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)

suv = []
for name in names:
    kinds = types.get(name, [])
    has_suv = False
    for k in kinds:
        if "suv" in k.lower():
            has_suv = True
    if has_suv:
        suv.append(name)

best_name = None
best_rating = -1.0
for name in suv:
    info = llm.extract(f"{name}: {reviews.get(name, '')}", Rating, instructions="Give the average customer rating out of 5 for this car rental company as a number.")
    if info.rating > best_rating:
        best_rating = info.rating
        best_name = name

if best_name is None:
    print("I could not find a car rental company in Los Angeles with SUVs available.")
else:
    print(f"Car rental companies in Los Angeles with SUVs: {', '.join(suv)}")
    print(f"Highest rated: {best_name}, rating {best_rating} out of 5")
```