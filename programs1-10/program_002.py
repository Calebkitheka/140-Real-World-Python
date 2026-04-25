# write a program to calculate daily sales and average total values for an e-commerce dashboard #
sales1 = float(input("Enter sales for product 1: 100.00 "))
sales2 = float(input("Enter sales for product 2: 150.00 "))
totalsales = sales1 + sales2
avg_transaction = totalsales / 2
print(f"Total Sales: ${totalsales:.2f}")
print(f"Average Transaction: ${avg_transaction:.2f}")