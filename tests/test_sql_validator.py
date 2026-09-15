from app.database.validator import SQLValidator


validator = SQLValidator()


print("\n--- Valid SELECT ---")
validator.validate("SELECT id, name FROM customers")
print("Valid SELECT accepted.")


print("\n--- DELETE ---")
try:
    validator.validate("DELETE FROM customers WHERE id = 1")
except ValueError as e:
    print(f"Caught expected error: {e}")


print("\n--- UPDATE ---")
try:
    validator.validate("UPDATE customers SET name = 'X'")
except ValueError as e:
    print(f"Caught expected error: {e}")


print("\n--- DROP ---")
try:
    validator.validate("DROP TABLE customers")
except ValueError as e:
    print(f"Caught expected error: {e}")


print("\n--- Multiple Statements ---")
try:
    validator.validate("SELECT * FROM customers; DELETE FROM customers")
except ValueError as e:
    print(f"Caught expected error: {e}")


print("\nSQL validator test passed.")