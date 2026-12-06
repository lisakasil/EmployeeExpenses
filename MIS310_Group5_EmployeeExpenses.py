#An employee submits the following five travel expenses:
expenses = [185.50, 72.25, 310.00, 48.75, 125.00]

#1. Display the first and last expense.
print(f'First Expense: ${expenses[0]:.2f}')
print(f'Last Expense: ${expenses[-1]:.2f}')

#2. The second expense was entered incorrectly. Change it from $72.25 to $82.25.
expenses[1] = 82.25
print(expenses)

#3. Add a new expense of $95.50 to the end of the list.
expenses.append(95.50)
print(expenses)

#4. Display the number of expenses.
print('Number of Expenses:', len(expenses))

#5. Display the lowest and highest expense.
print(f'Lowest Expense: ${min(expenses):.2f}')
print(f'Highest Expense: ${max(expenses):.2f}')

#6. Calculate the total expenses.
total = sum(expenses)
print(f"Total expenses: ${total:.2f}")

#7. Calculate the average expense.
average = total / len(expenses)
print(f"Average expense: ${average:.2f}")

#8. Create a sorted copy of the list without changing the original list.
sorted_expenses = sorted(expenses)
print("Original expenses:", expenses)
print("Sorted expenses:", sorted_expenses)

#9. Display the three lowest expenses using slicing
print("Three lowest expenses:", sorted_expenses[:3])

#10. Management considers any expense over $200 unusually high. Display all expenses over $200 without using a loop.
high_expenses = list(filter(lambda x: x > 200, expenses))
print("Expenses over $200:", high_expenses)