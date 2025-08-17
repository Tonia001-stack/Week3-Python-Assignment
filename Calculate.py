def calculate_discount(price, discount_percent):
   """
   Calculate the final price after applying a discount.
   Only applies discount if it's 20% or higher.
   
   Args:
       price: Original price of the item
       discount_percent: Discount percentage (as a number, e.g., 20 for 20%)
   
   Returns:
       Final price after discount (or original price if discount < 20%)
   """
   # STEP 1: Check if the discount percentage is 20% or higher
   if discount_percent >= 20:
       
       # STEP 2a: Calculate the discount amount
       # Example: If price is $100 and discount is 25%
       # discount_amount = 100 * (25 / 100) = 100 * 0.25 = $25
       discount_amount = price * (discount_percent / 100)
       
       # STEP 2b: Subtract the discount amount from original price
       # final_price = $100 - $25 = $75
       final_price = price - discount_amount
       
       # STEP 2c: Return the discounted price
       return final_price
       
   else:
       # STEP 1 (alternative): If discount is less than 20%, no discount applied
       # Simply return the original price unchanged
       return price

# MAIN PROGRAM.
# STEP 1: Get user input for original price and discount percentage

try:
   # Ask the user to enter the original price of the item
   # float() converts the input string to a decimal number
   original_price = float(input("Enter the original price of the item: $"))
   
   # Ask the user to enter the discount percentage
   # Example: User enters 25 (meaning 25%)
   discount_percentage = float(input("Enter the discount percentage: "))
   
   # STEP 2: Use the calculate_discount function to get the final price
   # This calls our function above with the user's input values
   final_price = calculate_discount(original_price, discount_percentage)
   
   # STEP 3: Display the result to the user
   # Check if discount was actually applied (20% or more)
   if discount_percentage >= 20:
       # If discount was applied, show the new discounted price
       print(f"Discount applied! Final price: ${final_price:.2f}")
   else:
       # If no discount was applied, show original price
       print(f"No discount applied (less than 20%). Price remains: ${final_price:.2f}")
       
except ValueError:
   # STEP 4: Handle errors if user enters invalid input (like letters instead of numbers)
   print("Please enter valid numbers for price and discount percentage.")

   # And we have just creted a Function and tested it with our user😎....