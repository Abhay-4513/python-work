def get_valid_int(prompt: str, min_val: int = 1) -> int:
  """Prompt until the user enters an integer greater than or equal to min_val."""
  while True:
    try:
      value = int(input(prompt))
      if value < min_val:
        print(f"Please enter a number greater than or equal to {min_val}.")
        continue
      return value
    except ValueError:
      print("Invalid input. Please enter a whole number.")


def get_valid_float(prompt: str, min_val: float = 0.0) -> float:
  """Prompt until the user enters a number greater than or equal to min_val."""
  while True:
    try:
      value = float(input(prompt))
      if value < min_val:
        print(f"Please enter a value greater than or equal to {min_val}.")
        continue
      return value
    except ValueError:
      print("Invalid input. Please enter a numeric value.")


def calculate_sgpa() -> None:
  print("--- SGPA Calculator ---")
  num_subjects = get_valid_int("Enter the number of subjects: ", min_val=1)

  total_credit_points = 0.0
  total_credits = 0.0

  for i in range(1, num_subjects + 1):
    print(f"\nSubject {i}:")
    credits = get_valid_float(f"  Enter credits for subject {i}: ", min_val=0.0)
    grade_point = get_valid_float(
        f"  Enter grade point earned for subject {i} (e.g., 0 to 10): ",
        min_val=0.0,
    )

    total_credit_points += credits * grade_point
    total_credits += credits

  if total_credits == 0:
    print("\nTotal credits cannot be zero. SGPA cannot be calculated.")
    return

  sgpa = total_credit_points / total_credits
  print(f"\nTotal Credits: {total_credits:.2f}")
  print(f"Total Credit Points: {total_credit_points:.2f}")
  print(f"Your SGPA is: {sgpa:.2f}")


if __name__ == "__main__":
  calculate_sgpa()