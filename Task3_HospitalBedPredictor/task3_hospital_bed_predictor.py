def get_int(prompt, min_val=0, max_val=None):
    while True:
        try:
            value = int(input(prompt))
            if value < min_val:
                print(f"Error! Value must be >= {min_val}.")
            elif max_val is not None and value > max_val:
                print(f"Error! Value must be <= {max_val}.")
            else:
                return value
        except ValueError:
            print("Invalid input! Please enter a whole number.")

def classify_availability(total_beds, avg_net):
    if avg_net <= 0:
        return "Available"
    if avg_net >= total_beds * 0.05:
        return "Critical Shortage"
    elif avg_net >= total_beds * 0.02:
        return "Limited"
    else:
        return "Available"

def get_daily_data(num_days):
    net_occupancies = []
    for day in range(1, num_days + 1):
        print(f"  -- Day {day} --")
        admissions = get_int("    Admissions : ", min_val=0)
        discharges = get_int("    Discharges : ", min_val=0)
        net_occupancies.append(admissions - discharges)
    return net_occupancies

def main():
    print("===== Hospital Bed Availability Predictor =====")
    total_beds = get_int("Enter total number of beds (50-1000): ", 50, 1000)
    num_days = get_int("Enter monitoring period in days (5-10): ", 5, 10)
    print()
    net_occupancies = get_daily_data(num_days)
    cumulative = sum(net_occupancies)
    if cumulative > total_beds:
        print(f"  [Warning] Net occupancy clamped to {total_beds}.")
        cumulative = total_beds
    avg_net = cumulative / num_days
    status = classify_availability(total_beds, avg_net)
    print(f"\nTotal Beds                           : {total_beds}")
    print(f"Average Daily Net Occupancy Increase : {avg_net:.1f}")
    print(f"Bed Availability Status              : {status}")

if __name__ == "__main__":
    main()
