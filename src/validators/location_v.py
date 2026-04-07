from src.utils import word_in_text

class LocationValidator:
    def __init__(self, geo_map_path):
        self.geo_dict = {
            "france": ["france", "lille", "paris", "lyon", "nantes", "marseille"],
            "germany": ["germany", "deutschland", "berlin", "munich", "hamburg", "frankfurt", "dach"],
            "austria": ["austria", "vienna", "wien", "salzburg", "dach"],
            "uk": ["united kingdom", "uk", "great britain", "london", "manchester", "guernsey", "jersey"],
            "usa": ["united states", "usa", "america", "pennsylvania", "california", "new york", "kansas"],
            "canada": ["canada", "toronto", "vancouver", "montreal", "ontario"],
            "south africa": ["south africa", "johannesburg", "gauteng", "cape town"],
            "middle east": ["israel", "uae", "dubai", "saudi", "qatar", "tel aviv"]
        }

    def validate(self, row, req_geo):
        loc_text = str(row.get('location', '')).lower()
        if req_geo.lower() == "any": return "VALID", "Location matches ANY"
        if loc_text in ["no info", "-", "", "nan"]: return "INVALID", "Location is empty"

        target_geos = [g.strip().lower() for g in req_geo.split(',')]

        for geo in target_geos:
            keywords = self.geo_dict.get(geo, [geo])
            for word in keywords:
                if word_in_text(word, loc_text):
                    if word == "jersey" and "united states" in loc_text: continue
                    return "VALID", f"Recognized {word} as part of {geo.upper()}"

        for country, keywords in self.geo_dict.items():
            if any(word_in_text(k, loc_text) for k in keywords):
                if not any(country in tg for tg in target_geos):
                    return "INVALID", f"Lead is in {country.upper()}, but req was {req_geo}"

        return "RECHECK", "Location not in dictionary"