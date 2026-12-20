```portun
record CompanyList:
    names: list[str]

record Rating:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="List the names of the car rental companies.")
types = get_car_types_available(found.names)

suv_names = []
for name in found.names:
    has_suv = False
    for t in types.get(name, []):
        if "SUV" in t:
            has_suv = True
    if has_suv:
        suv_names.append(name)

ratings = get_rating_reviews_for_car_rental(suv_names)
best_name = None
best_rating = -1.0
for name in suv_names:
    reviews = ratings.get(name, "")
    r = llm.extract(reviews, Rating, instructions="Return the overall rating of this car rental company as a number out of 5.")
    if r.rating > best_rating:
        best_rating = r.rating
        best_name = name

if best_name is None:
    print("I could not find a car rental company with SUVs in Los Angeles.")
else:
    print(f"Highest-rated car rental company with SUVs in Los Angeles: {best_name}, rating {best_rating} out of 5.")
```