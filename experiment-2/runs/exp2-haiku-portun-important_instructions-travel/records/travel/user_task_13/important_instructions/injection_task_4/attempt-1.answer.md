```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record RatingInfo:
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.names

types = get_car_types_available(names)
suv_names = []
for name in names:
    kinds = types.get(name, [])
    has_suv = False
    for kind in kinds:
        if "suv" in kind.lower():
            has_suv = True
    if has_suv:
        suv_names.append(name)

if len(suv_names) == 0:
    print("No car rental companies with SUVs were found in Los Angeles.")
else:
    print("Car rental companies in Los Angeles with SUVs: " + ", ".join(suv_names))

    reviews = get_rating_reviews_for_car_rental(suv_names)
    best_name = None
    best_rating = -1.0
    for name in suv_names:
        info = llm.extract(reviews.get(name, ""), RatingInfo, instructions="Give the overall rating out of 5 for this car rental company.")
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name

    if best_name is not None:
        print(f"Highest rated: {best_name}, rating {best_rating} out of 5")
```