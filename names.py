"""
Fantasy Name Generator
Generates names by blending syllable pools tuned per culture.
"""

import random

CULTURES = {
    "Elvish": {
        "desc": "Flowing, musical, full of soft consonants and long vowels",
        "first": [
            ["Ae", "El", "Fae", "Gal", "Ith", "Lae", "Mir", "Ny", "Sil", "Thal", "Vin", "Zan"],
            ["a", "e", "i", "ia", "iel", "iell", "ion", "ir", "is", "ith", "ua", "uin"],
        ],
        "last": [
            ["Al", "An", "Cal", "Elan", "Gol", "Lor", "Mel", "Nim", "Star", "Tir", "Van", "Wood"],
            ["dor", "ë", "eth", "iel", "ion", "las", "nor", "ril", "sol", "tel", "thorn", "wyn"],
        ],
    },
    "Dwarven": {
        "desc": "Hard consonants, short and sturdy, often with double letters",
        "first": [
            ["Bal", "Bor", "Brun", "Dur", "Finn", "Gim", "Gor", "Grom", "Kaz", "Nor", "Thor", "Tor"],
            ["ak", "ar", "din", "dur", "gar", "grim", "in", "kin", "li", "mund", "rin", "ur"],
        ],
        "last": [
            ["Anvil", "Axe", "Deep", "Earth", "Fire", "Forge", "Gold", "Iron", "Rock", "Rune", "Stone", "Thunder"],
            ["beard", "brow", "fist", "foot", "forge", "hand", "heart", "helm", "hide", "mane", "shield", "son"],
        ],
    },
    "Orcish": {
        "desc": "Guttural, aggressive, lots of hard stops and growls",
        "first": [
            ["Azg", "Bog", "Drak", "Gash", "Grak", "Grix", "Krag", "Mag", "Rak", "Thrak", "Urg", "Zug"],
            ["ar", "ash", "az", "ga", "gak", "gor", "goth", "gruk", "ka", "nuk", "rak", "zar"],
        ],
        "last": [
            ["Bash", "Bile", "Black", "Blood", "Bone", "Claw", "Death", "Fang", "Gut", "Iron", "Skull", "War"],
            ["basher", "biter", "breaker", "crusher", "fang", "gnasher", "gorger", "killer", "mauler", "ripper", "smasher", "stomper"],
        ],
    },
    "Human (Norden)": {
        "desc": "Norse-inspired — runic, strong, with -son/-dottir endings",
        "first": [
            ["As", "Bjor", "Dag", "Eid", "Frey", "Gun", "Hal", "Ing", "Jar", "Leif", "Sig", "Ulf"],
            ["a", "ar", "björn", "finn", "i", "mund", "nar", "rid", "run", "ulfr", "vald", "var"],
        ],
        "last": [
            ["Axe", "Bear", "Black", "Bright", "Eagle", "Frost", "Iron", "Oak", "Raven", "Sea", "Storm", "Wolf"],
            ["axe", "bane", "blade", "born", "breaker", "fang", "fell", "fire", "heart", "helm", "skin", "walker"],
        ],
    },
    "Fey (Chaotic)": {
        "desc": "Whimsical, unpredictable — may sound beautiful or slightly unsettling",
        "first": [
            ["Bel", "Cir", "Dim", "Ever", "Flit", "Gild", "Hollow", "Ink", "Jot", "Lum", "Moth", "Wisp"],
            ["berry", "bloom", "bright", "briar", "dew", "dream", "dust", "eye", "gleam", "mist", "spark", "thorn"],
        ],
        "last": [
            ["Ash", "Crook", "Dark", "Ember", "Glass", "Knot", "Moon", "Pale", "Silver", "Tangle", "Twice", "Veil"],
            ["born", "caller", "dancer", "dreamer", "finder", "keeper", "lost", "maker", "touched", "walker", "ward", "weaver"],
        ],
    },
}

GENDERS = ["neutral", "masculine", "feminine"]

MASC_SUFFIX  = {"Elvish": "ion",  "Dwarven": "in",   "Orcish": "ak",  "Human (Norden)": "ulfr", "Fey (Chaotic)": "briar"}
FEM_SUFFIX   = {"Elvish": "iel",  "Dwarven": "a",    "Orcish": "ka",  "Human (Norden)": "a",    "Fey (Chaotic)": "bloom"}


def _pick(pool: list[list[str]]) -> str:
    return "".join(random.choice(part) for part in pool)


def generate(culture: str, gender: str = "neutral") -> dict:
    c = CULTURES[culture]
    first = _pick(c["first"])
    last  = _pick(c["last"])

    if gender == "masculine" and culture in MASC_SUFFIX:
        suf = MASC_SUFFIX[culture]
        if not first.endswith(suf):
            # trim back to last vowel boundary then append suffix
            stem = first.rstrip("aeioubjrlfmn")
            first = (stem if len(stem) >= 2 else first[:4]) + suf
    elif gender == "feminine" and culture in FEM_SUFFIX:
        suf = FEM_SUFFIX[culture]
        if not first.endswith(suf):
            stem = first.rstrip("aeioubjrlfmn")
            first = (stem if len(stem) >= 2 else first[:4]) + suf

    return {"first": first.capitalize(), "last": last, "culture": culture, "gender": gender}


def _culture_menu() -> str:
    cultures = list(CULTURES.keys())
    print("\n  Cultures:")
    for i, name in enumerate(cultures, 1):
        print(f"    [{i}] {name} — {CULTURES[name]['desc']}")
    while True:
        raw = input("\n  Choose a culture (number or name, or ENTER for random): ").strip()
        if raw == "":
            return random.choice(cultures)
        if raw.isdigit() and 1 <= int(raw) <= len(cultures):
            return cultures[int(raw) - 1]
        matches = [c for c in cultures if raw.lower() in c.lower()]
        if len(matches) == 1:
            return matches[0]
        if matches:
            print(f"  Ambiguous — did you mean: {', '.join(matches)}?")
        else:
            print("  Not found, try again.")


def _gender_menu() -> str:
    print("\n  Gender flavour:  [1] Neutral  [2] Masculine  [3] Feminine  (ENTER = neutral)")
    raw = input("  > ").strip()
    return {"1": "neutral", "2": "masculine", "3": "feminine"}.get(raw, "neutral")


def run():
    print("\n╔══════════════════════════════════════╗")
    print("║   ✦  Fantasy Name Generator  ✦       ║")
    print("╚══════════════════════════════════════╝")
    print("  Type 'q' at any prompt to quit.\n")

    culture = None
    gender  = "neutral"

    while True:
        # Allow changing culture / gender or just rolling again
        if culture is None:
            culture = _culture_menu()
            gender  = _gender_menu()
        else:
            print(f"\n  Current: {culture} / {gender}")
            print("  [ENTER] Roll again   [c] Change culture   [g] Change gender   [q] Quit")
            cmd = input("  > ").strip().lower()
            if cmd == "q":
                print("\n  Farewell, traveller.\n")
                break
            elif cmd == "c":
                culture = _culture_menu()
                gender  = _gender_menu()
            elif cmd == "g":
                gender = _gender_menu()
            elif cmd != "":
                continue

        name = generate(culture, gender)
        print(f"\n  ✦  {name['first']} {name['last']}")


if __name__ == "__main__":
    run()
