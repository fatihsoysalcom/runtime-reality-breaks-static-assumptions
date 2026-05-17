import time
import random

def fetch_discount_percentage():
    """
    Simulates fetching a discount percentage from an external service.
    Statically, one might assume this always returns a valid integer quickly.
    """
    print("\n--- Attempting to fetch discount from external service ---")
    time.sleep(random.uniform(0.1, 1.5)) # Simulate network latency

    # --- Runtime Reality 1: Network failure or timeout ---
    if random.random() < 0.3: # 30% chance of simulated failure
        print("Error: Could not connect to discount service (simulated network error).")
        raise ConnectionError("Simulated network connection error.")

    # --- Runtime Reality 2: Service returns unexpected data (e.g., invalid discount) ---
    # Includes valid, negative, and excessively high discounts to show varied runtime outcomes
    discount = random.choice([5, 10, 15, 20, 25, 50, -10, 110])
    if discount < 0 or discount > 100:
        print(f"Warning: Service returned an unusual discount value: {discount}%")
    else:
        print(f"Successfully fetched discount: {discount}%")
    return discount

def get_user_price():
    """
    Prompts the user for a product price.
    Statically, we assume the user will always enter valid numeric input.
    """
    print("\n--- Getting user input for product price ---")
    while True:
        price_str = input("Please enter the product price: ")
        try:
            # --- Runtime Reality 3: User enters non-numeric or invalid input ---
            price = float(price_str)
            if price < 0:
                print("Price cannot be negative. Please try again.")
                continue
            return price
        except ValueError:
            print("Invalid input. Please enter a numeric value for the price.")

def calculate_final_price(original_price, discount_percentage):
    """
    Calculates the final price after applying a discount.
    Statically, this calculation looks straightforward, assuming valid inputs.
    """
    print("\n--- Calculating final price ---")
    # --- Runtime Reality 4: Unexpected discount value leads to illogical result ---
    if discount_percentage < 0:
        print(f"Note: Applying a negative discount ({discount_percentage}%) effectively increases the price!")
    elif discount_percentage > 100:
        print(f"Note: Applying a discount greater than 100% ({discount_percentage}%) results in a negative final price!")

    final_price = original_price * (1 - discount_percentage / 100)
    return final_price

def main():
    print("\n--- Demonstrating Runtime Reality vs. Static Assumptions ---")

    # Initialize discount to a safe default
    discount = 0
    try:
        discount = fetch_discount_percentage()
    except ConnectionError as e:
        # This block handles a specific runtime failure (network error)
        print(f"Using default discount (0%) due to service error: {e}")
    except Exception as e:
        # Catches any other unexpected errors from the discount service
        print(f"An unexpected error occurred while fetching discount: {e}")
        print("Using default discount (0%).")

    price = 0
    try:
        price = get_user_price()
    except Exception as e:
        # Although `get_user_price` handles ValueError internally, this catches any other unforeseen issues
        print(f"An unexpected error occurred while getting price: {e}")
        print("Exiting.")
        return

    if price > 0:
        final_price = calculate_final_price(price, discount)
        print(f"\n--- Summary ---")
        print(f"Original Price: ${price:.2f}")
        print(f"Discount Applied: {discount}%")
        print(f"Final Price: ${final_price:.2f}")
    else:
        print("No valid price entered. Exiting.")

if __name__ == "__main__":
    main()
