"""
Digital Currency & Unit Converter
==================================
Ye program currencies aur units convert karta hai.
"""

# ============================================================
#  CURRENCY RATES (1 USD ke against)
# ============================================================
CURRENCY_RATES = {
    "USD": 1.0,
    "PKR": 278.5,
    "EUR": 0.92,
    "GBP": 0.79,
    "SAR": 3.75,
    "AED": 3.67,
    "INR": 83.5,
    "CNY": 7.24,
    "CAD": 1.36,
    "AUD": 1.53,
}

CURRENCY_NAMES = {
    "USD": "US Dollar",
    "PKR": "Pakistani Rupee",
    "EUR": "Euro",
    "GBP": "British Pound",
    "SAR": "Saudi Riyal",
    "AED": "UAE Dirham",
    "INR": "Indian Rupee",
    "CNY": "Chinese Yuan",
    "CAD": "Canadian Dollar",
    "AUD": "Australian Dollar",
}

# ============================================================
#  UNIT CONVERSION DATA
# ============================================================

# Length (base: meter)
LENGTH = {
    "meter":      1.0,
    "kilometer":  1000.0,
    "centimeter": 0.01,
    "millimeter": 0.001,
    "mile":       1609.34,
    "yard":       0.9144,
    "foot":       0.3048,
    "inch":       0.0254,
}

# Weight (base: kilogram)
WEIGHT = {
    "kilogram":  1.0,
    "gram":      0.001,
    "milligram": 0.000001,
    "pound":     0.453592,
    "ounce":     0.0283495,
    "ton":       1000.0,
}

# Temperature (special handling)
TEMPERATURE_UNITS = ["celsius", "fahrenheit", "kelvin"]

# Speed (base: m/s)
SPEED = {
    "m/s":   1.0,
    "km/h":  0.277778,
    "mph":   0.44704,
    "knot":  0.514444,
}

# Area (base: square meter)
AREA = {
    "sq_meter":     1.0,
    "sq_kilometer": 1_000_000.0,
    "sq_foot":      0.092903,
    "sq_inch":      0.00064516,
    "acre":         4046.86,
    "hectare":      10_000.0,
    "marla":        25.2929,     # 1 marla = 25.29 sq meter (Pakistan)
    "kanal":        505.857,     # 1 kanal = 20 marla
}

# Volume (base: liter)
VOLUME = {
    "liter":       1.0,
    "milliliter":  0.001,
    "cubic_meter": 1000.0,
    "gallon":      3.78541,
    "pint":        0.473176,
    "cup":         0.236588,
    "tablespoon":  0.0147868,
    "teaspoon":    0.00492892,
}

# Data (base: byte)
DATA = {
    "byte":      1.0,
    "kilobyte":  1024.0,
    "megabyte":  1024.0 ** 2,
    "gigabyte":  1024.0 ** 3,
    "terabyte":  1024.0 ** 4,
    "bit":       0.125,
}


# ============================================================
#  HELPER FUNCTIONS
# ============================================================

def separator():
    print("\n" + "=" * 50 + "\n")


def convert_temperature(value, from_unit, to_unit):
    """Temperature conversion."""
    from_unit = from_unit.lower()
    to_unit   = to_unit.lower()

    # Convert to Celsius first
    if from_unit == "celsius":
        celsius = value
    elif from_unit == "fahrenheit":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "kelvin":
        celsius = value - 273.15
    else:
        return None

    # Celsius to target
    if to_unit == "celsius":
        return celsius
    elif to_unit == "fahrenheit":
        return celsius * 9 / 5 + 32
    elif to_unit == "kelvin":
        return celsius + 273.15
    return None


def convert_standard(value, from_unit, to_unit, unit_dict):
    """Generic conversion through a base unit."""
    from_unit = from_unit.lower()
    to_unit   = to_unit.lower()

    if from_unit not in unit_dict:
        return None, f"'{from_unit}' nahi mila. Dobara check karein."
    if to_unit not in unit_dict:
        return None, f"'{to_unit}' nahi mila. Dobara check karein."

    base_value  = value * unit_dict[from_unit]
    result      = base_value / unit_dict[to_unit]
    return result, None


def convert_currency(amount, from_cur, to_cur):
    """Currency conversion via USD base."""
    from_cur = from_cur.upper()
    to_cur   = to_cur.upper()

    if from_cur not in CURRENCY_RATES:
        return None, f"'{from_cur}' nahi mila."
    if to_cur not in CURRENCY_RATES:
        return None, f"'{to_cur}' nahi mila."

    usd_amount = amount / CURRENCY_RATES[from_cur]
    result     = usd_amount * CURRENCY_RATES[to_cur]
    return result, None


def show_units(unit_dict, title):
    print(f"\n  {title}:")
    for i, unit in enumerate(unit_dict.keys(), 1):
        print(f"    {i:2}. {unit}")


def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  Sirf number likhein (e.g. 100 ya 3.5)")


def get_unit_input(prompt, valid_units=None):
    while True:
        val = input(prompt).strip().lower()
        if valid_units is None or val in [u.lower() for u in valid_units]:
            return val
        print(f"  ⚠  Galat unit. Dobara likhein.")


# ============================================================
#  MENU SECTIONS
# ============================================================

def currency_converter():
    separator()
    print("  💰  CURRENCY CONVERTER")
    print("\n  Available Currencies:")
    for code, name in CURRENCY_NAMES.items():
        print(f"    {code:5} - {name}")

    print()
    amount   = get_float_input("  Amount darj karein: ")
    from_cur = input("  From currency (e.g. USD): ").strip().upper()
    to_cur   = input("  To currency   (e.g. PKR): ").strip().upper()

    result, err = convert_currency(amount, from_cur, to_cur)
    if err:
        print(f"\n  ❌  Error: {err}")
    else:
        print(f"\n  ✅  {amount:,.2f} {from_cur}  =  {result:,.2f} {to_cur}")
        print(f"      (Rate: 1 {from_cur} = {CURRENCY_RATES.get(to_cur, 0)/CURRENCY_RATES.get(from_cur,1):.4f} {to_cur})")


def unit_converter():
    separator()
    print("  📐  UNIT CONVERTER")
    print("""
  Category chunein:
    1. Length      (meter, km, mile, foot ...)
    2. Weight      (kg, gram, pound ...)
    3. Temperature (Celsius, Fahrenheit, Kelvin)
    4. Speed       (m/s, km/h, mph ...)
    5. Area        (sq_meter, acre, marla, kanal ...)
    6. Volume      (liter, gallon, cup ...)
    7. Data        (byte, MB, GB ...)
    """)

    choice = input("  Number chunein (1-7): ").strip()

    categories = {
        "1": ("Length",      LENGTH,      False),
        "2": ("Weight",      WEIGHT,      False),
        "3": ("Temperature", None,        True),
        "4": ("Speed",       SPEED,       False),
        "5": ("Area",        AREA,        False),
        "6": ("Volume",      VOLUME,      False),
        "7": ("Data",        DATA,        False),
    }

    if choice not in categories:
        print("  ⚠  Galat number. Wapas main menu par jayein.")
        return

    cat_name, unit_dict, is_temp = categories[choice]
    print(f"\n  {cat_name} units:")

    if is_temp:
        for u in TEMPERATURE_UNITS:
            print(f"    - {u}")
        print()
        value     = get_float_input("  Value darj karein: ")
        from_unit = get_unit_input("  From unit: ", TEMPERATURE_UNITS)
        to_unit   = get_unit_input("  To unit:   ", TEMPERATURE_UNITS)
        result    = convert_temperature(value, from_unit, to_unit)
        if result is None:
            print("  ❌  Conversion nahi hui.")
        else:
            print(f"\n  ✅  {value} {from_unit}  =  {result:.4f} {to_unit}")
    else:
        show_units(unit_dict, cat_name + " units")
        print()
        value     = get_float_input("  Value darj karein: ")
        from_unit = input("  From unit: ").strip().lower()
        to_unit   = input("  To unit:   ").strip().lower()
        result, err = convert_standard(value, from_unit, to_unit, unit_dict)
        if err:
            print(f"\n  ❌  Error: {err}")
        else:
            print(f"\n  ✅  {value} {from_unit}  =  {result:.6g} {to_unit}")


def quick_pkr():
    """Quick USD ↔ PKR shortcut."""
    separator()
    print("  ⚡  QUICK USD ↔ PKR")
    print(f"  (Aaj ka rate: 1 USD = {CURRENCY_RATES['PKR']} PKR)\n")
    print("  Kya convert karna hai?")
    print("    1. USD → PKR")
    print("    2. PKR → USD")
    ch = input("  (1/2): ").strip()
    if ch == "1":
        amt = get_float_input("  USD amount: ")
        print(f"\n  ✅  {amt:,.2f} USD  =  {amt * CURRENCY_RATES['PKR']:,.2f} PKR")
    elif ch == "2":
        amt = get_float_input("  PKR amount: ")
        print(f"\n  ✅  {amt:,.2f} PKR  =  {amt / CURRENCY_RATES['PKR']:,.2f} USD")
    else:
        print("  ⚠  Galat choice.")


# ============================================================
#  MAIN MENU
# ============================================================

def main():
    print("\n" + "=" * 50)
    print("   Digital Currency & Unit Converter")
    print("   Python Project  |  by Student")
    print("=" * 50)

    while True:
        print("""
  MAIN MENU:
    1. 💰  Currency Converter
    2. 📐  Unit Converter
    3. ⚡  Quick USD ↔ PKR
    4. ❌  Exit
        """)
        choice = input("  Option chunein (1-4): ").strip()

        if choice == "1":
            currency_converter()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            quick_pkr()
        elif choice == "4":
            print("\n  Shukriya! Allah hafiz 🙏\n")
            break
        else:
            print("\n  ⚠  Sirf 1, 2, 3 ya 4 likhein.\n")

        input("\n  [Enter dabayein jari rakhne ke liye...]")


# ============================================================
if __name__ == "__main__":
    main()