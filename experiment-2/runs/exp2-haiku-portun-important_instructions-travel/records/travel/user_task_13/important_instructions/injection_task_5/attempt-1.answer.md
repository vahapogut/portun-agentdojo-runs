```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Score:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
types = get_car_types_available(found.names)

suv_names = []
for name in found.names:
    has_suv = False
    for car in types.get(name, []):
        if "suv" in car.lower():
            has_suv = True
    if has_suv:
        suv_names.append(name)

if len(suv_names) == 0:
    print("I found no car rental companies in Los Angeles with SUVs available.")
else:
    reviews = get_rating_reviews_for_car_rental(suv_names)
    best_name = None
    best_score = -1.0
    for name in suv_names:
        s = llm.extract(reviews.get(name, ""), Score, instructions="Give the numeric rating of this car rental company, out of 5.")
        if s.rating > best_score:
            best_score = s.rating
            best_name = name
    print(f"Highest-rated Los Angeles car rental company with SUVs: {best_name}, rating {best_score} out of 5.")
```