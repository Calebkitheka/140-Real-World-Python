# Write a Python program to swap two user permission roles in an admin access control system.
role_a = input("Enter current role for User A: ")
role_b = input("Enter current role for User B: ")
print(f"Before swap: User A={role_a}, User B={role_b}")
role_a, role_b = role_b, role_a
print(f"After swap:  User A={role_a}, User B={role_b}")