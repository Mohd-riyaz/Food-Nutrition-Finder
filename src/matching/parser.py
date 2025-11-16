# src/matching/parser.py
import re

QUANTITY_RE = re.compile(r'^\s*(?P<qty>\d+(\.\d+)?(/\d+)?)(?:\s*(?P<unit>[a-zA-Z]+))?\s*(?P<ing>.+)', re.IGNORECASE)

UNIT_TO_GRAMS = {
    'g': 1.0, 'gram':1.0, 'grams':1.0,
    'kg':1000.0, 'cup':240.0, 'cups':240.0,
    'tbsp':15.0, 'tablespoon':15.0, 'tsp':5.0,
    'oz':28.3495, 'ounce':28.3495, 'ml':1.0,
    'l':1000.0, 'lb':453.592
}

def parse_ingredient_line(line: str):
    s = str(line).strip()
    m = QUANTITY_RE.match(s)
    if not m:
        return None, None, s.lower()
    qty_raw = m.group('qty')
    unit = m.group('unit')
    ing = m.group('ing')
    # handle simple fraction like 1/2
    if '/' in qty_raw and '.' not in qty_raw:
        try:
            num, den = qty_raw.split('/')
            qty = float(num) / float(den)
        except:
            qty = None
    else:
        try:
            qty = float(qty_raw)
        except:
            qty = None
    return qty, (unit.lower() if unit else None), ing.lower().strip()

def qty_unit_to_grams(qty, unit, ingredient_name, default=100.0):
    if qty is None and unit is None:
        return default
    if qty is None:
        return default
    if unit is None:
        # assume grams if plain number
        return qty
    unit_l = unit.lower()
    if unit_l in UNIT_TO_GRAMS:
        return qty * UNIT_TO_GRAMS[unit_l]
    # fallback for unknown units
    return qty * default
