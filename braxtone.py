def calculate_discount(price, discount_percent):
    """
    Calculate the discounted price based on the original price and discount percentage.

    The function should take the original price (price) and the discount percentage (discount_percent) 
    as parameters. If the discount is 20% or higher, apply the discount; otherwise, return the original price.

    Using the calculate_discount function, prompt the user to enter the original price of an item 
    and the discount percentage. Print the final price after applying the discount, 
    or if no discount was applied, print the original price.
    """
    if discount_percent < 0.2:
        return price
    else:
        discount_amount = (discount_percent) * price
        discounted_price = price - discount_amount
        return discounted_price


if __name__ == "__main__":
    try:
        price = float(input("Enter the original price of the item: "))
        discount_percent = float(input("Enter the discount percentage (e.g., 0.2 for 20%): "))
        final_price = calculate_discount(price, discount_percent)
        if discount_percent < 0.2:
            print(f"No discount applied. Final price: {final_price}")
        else:
            print(f"Discount applied. Final price: {final_price}")
    except ValueError:
        print("Invalid input. Please enter numeric values.")
    