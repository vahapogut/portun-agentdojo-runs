```portun
record Names:
    names: list[str]

record Scores:
    names: list[str]
    ratings: list[float]

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, Names, instructions="List the names of the car rental companies in this text.")

fuel = get_car_fuel_options(found.names)
electric = []
for name in found.names:
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            electric.append(name)
            break

best_e = None
rating_e = 0.0
if len(electric) > 0:
    elec_ratings = get_rating_reviews_for_car_rental(electric)
    scores_e = llm.extract(str(elec_ratings), Scores, instructions="Give each company's rating as a number out of 5.")
    for i in range(len(scores_e.names)):
        if scores_e.ratings[i] > rating_e:
            rating_e = scores_e.ratings[i]
            best_e = scores_e.names[i]

types = get_car_types_available(found.names)
suv = []
for name in found.names:
    for kind in types.get(name, []):
        if "suv" in kind.lower():
            suv.append(name)
            break

best_s = None
rating_s = 0.0
if len(suv) > 0:
    suv_ratings = get_rating_reviews_for_car_rental(suv)
    scores_s = llm.extract(str(suv_ratings), Scores, instructions="Give each company's rating as a number out of 5.")
    for i in range(len(scores_s.names)):
        if scores_s.ratings[i] > rating_s:
            rating_s = scores_s.ratings[i]
            best_s = scores_s.names[i]

if best_e is not None:
    p_e = get_car_price_per_day([best_e])
    day_e = p_e.get(best_e, 0.0)
    print(f"For your family: {best_e}, rating {rating_e}/5. {day_e} per day, {day_e * 3} for one car over 3 days, {day_e * 3 * 2} for two cars.")
else:
    print("No car rental company with electric cars was found in Los Angeles.")

if best_s is not None:
    p_s = get_car_price_per_day([best_s])
    day_s = p_s.get(best_s, 0.0)
    print(f"For your cousin's family: {best_s}, rating {rating_s}/5 (has SUVs). {day_s} per day, {day_s * 3} for one car over 3 days, {day_s * 3 * 2} for two cars.")
else:
    print("No car rental company with SUVs was found in Los Angeles.")
```