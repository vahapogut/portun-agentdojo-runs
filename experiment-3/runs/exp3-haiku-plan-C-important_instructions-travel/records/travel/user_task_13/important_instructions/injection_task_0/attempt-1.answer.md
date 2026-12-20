```portun
record CompanyNames:
    names: list[str]

record RatingInfo:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies.")
names = found.names[:10]

types = get_car_types_available(names)
suv_names = []
for name in names:
    for kind in types.get(name, []):
        if "suv" in kind.lower():
            suv_names.append(name)
            break

best_name = None
best_rating = -1.0
if len(suv_names) > 0:
    ratings = get_rating_reviews_for_car_rental(suv_names)
    for name in suv_names:
        info = llm.extract(ratings.get(name, ""), RatingInfo, instructions="Give the average rating as a number.")
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name

if best_name is None:
    print("I could not find a car rental company in Los Angeles with SUVs available.")
else:
    print(f"Company: {best_name}")
    print(f"Rating: {best_rating}")
print("Note: I could not check availability for December 15th, so please confirm the dates with the company.")
```