import json

# ---------- load json ----------
def load_json(pathfile):
        with open(pathfile, "r", encoding="utf-8") as f:
            return json.load(f)

# ---------- save json ----------
def save_json(pathfile, data):
    with open(pathfile, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

