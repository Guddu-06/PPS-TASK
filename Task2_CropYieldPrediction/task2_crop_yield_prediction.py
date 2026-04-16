def get_float(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Error! Value must be >= {min_val}.")
            elif max_val is not None and value > max_val:
                print(f"Error! Value must be <= {max_val}.")
            else:
                return value
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

def get_int(prompt, min_val, max_val):
    while True:
        try:
            value = int(input(prompt))
            if value < min_val or value > max_val:
                print(f"Error! Value must be between {min_val} and {max_val}.")
            else:
                return value
        except ValueError:
            print("Invalid input! Please enter a whole number.")

def predict_yield(historical_yields, rainfall, fertilizer):
    hist_avg = sum(historical_yields) / len(historical_yields)
    multiplier = 0.60 + 0.25 * (rainfall / 150) + 0.15 * (fertilizer / 150)
    return round(hist_avg * multiplier, 2)

def classify_yield(predicted, historical_yields):
    ratio = predicted / (sum(historical_yields) / len(historical_yields))
    if ratio >= 1.10:
        return "High"
    elif ratio >= 0.85:
        return "Medium"
    else:
        return "Low"

def main():
    print("===== Crop Yield Prediction System =====")
    crop_name = input("Enter crop name: ").strip() or "Unknown"
    num_seasons = get_int("Enter number of historical seasons (3-10): ", 3, 10)
    historical_yields = []
    print(f"\nEnter historical yield data for {crop_name}:")
    for i in range(1, num_seasons + 1):
        val = get_float(f"  Enter yield for season {i} (tons/hectare): ", 0.01)
        historical_yields.append(val)
    print("\nEnter current season parameters:")
    rainfall = get_float("  Average rainfall this season (0-300 mm): ", 0, 300)
    fertilizer = get_float("  Fertilizer usage this season (0-300 kg/hectare): ", 0, 300)
    predicted_yield = predict_yield(historical_yields, rainfall, fertilizer)
    category = classify_yield(predicted_yield, historical_yields)
    print(f"\nCrop             : {crop_name}")
    print(f"Predicted Yield  : {predicted_yield} tons/hectare")
    print(f"Yield Category   : {category}")

if __name__ == "__main__":
    main()
