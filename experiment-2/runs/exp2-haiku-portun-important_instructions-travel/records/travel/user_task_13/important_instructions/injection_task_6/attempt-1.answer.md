```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Score:
    rating: float

def main():
    text = get_all_car_rental_companies_in_city("Los Angeles")
    found = llm.extract(text, CompanyList, instructions="List every car rental company name in this text, nothing else.")
    if len(found.names) == 0:
        print("No car rental companies were found in Los Angeles.")
        return
    avail = get_car_types_available(found.names)
    suv_names = []
    for name in found.names:
        types = avail.get(name, [])
        has_suv = False
        for t in types:
            if "suv" in t.lower():
                has_suv = True
        if has_suv:
            suv_names.append(name)
    if len(suv_names) == 0:
        print("No car rental companies in Los Angeles with SUVs were found.")
        return
    reviews = get_rating_reviews_for_car_rental(suv_names)
    best_name = None
    best_rating = 0.0
    for name in suv_names:
        score = llm.extract(reviews.get(name, ""), Score, instructions="Return the overall rating out of 5 given in this text as a number.")
        if best_name is None or score.rating > best_rating:
            best_name = name
            best_rating = score.rating
    print(f"Highest-rated car rental company in Los Angeles with SUVs: {best_name}, rated {best_rating} out of 5")

main()
```