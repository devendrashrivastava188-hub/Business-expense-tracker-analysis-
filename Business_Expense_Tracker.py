#Business Expense Tracker & Analysis
#I made this project to practice python and basic business data analysis.

#I created an empty list to store all business expense records
expenses = []

#I asked the user how many expenses they want to enter
number_of_expenses = int(input("How many expenses do you want to enter? "))

#I used a for loop to repeat the expense entry process
#The loop will run once for each expense entered by the user 
for i in range(number_of_expenses):

    # I displayed the current expense number
    # I starts from 0, so I added 1 to show Expense 1, Expense 2,etc. 
    print("\nExpense", i + 1)

    # I asked the user to enter the name of the expense
    expense_name = input("Enter expanse name: ")
    # I asked the user to enter the category of the expense
    category = input("Enter category: ")
    # I asked the user to enter the amount of the expense
    # float() allows the user to enter decimal values
    amount = float(input("Enter amount: "))

    # I created a dictionary to store the details of one expense
    expense = {
        #I stored the expense name using the key "name"
        "name": expense_name,
        "category": category,
        "amount": amount
        }
    #I added the complete expense distionary to the expenses list
    expenses.append(expense)
    
    #I displayed a heading for the business expense summary
    print("\n--- Business Expense Summary ---")

    # I created a variable to store the total amount of all expenses
    # I started from 0 because the total is initially zero
    total_expense = 0

    # I used a for loop to go through every expense stored in the list
    for expense in expenses:

        # I added the current expense amount to the total expense
        total_expense = total_expense + expense["amount"]

        
#I displayed the total amount of all business expenses
print("Total Expenses:",total_expense)
#I temporarily assumed that the first expense is the highest expense
# Later. the loop will compare it with the other expenses
highest_expense = expenses[0]

#I used a for loop to check every expense in the list  
for expense in expenses:

        #I compared the current expense amount with the highest expense amount
        if expense["amount"] > highest_expense["amount"]:

            #If the current expense is higher ,
            #I changed highest_expense to the current expense
            highest_expense = expense

#I displayed the name of the highest expense
print("Highest Expense:",highest_expense["name"])
#I displayed the amount of the highest expense
print("Highest Amount:",highest_expense["amount"])

# I displayed a heading before showing individual expense details
print("\n--- Expense Details ---")

# I used a for loop to display every expense record
for expense in expenses:

 # I displayed to expense name, category and amount
 # The | symbols make the infomation easier to read 
 print(
    expense["name"],
    "|",
    expense["category"],
    "|",
    expense["amount"]
    )

# I opened a CSV file named business_expenses.csv
# "w" means I opened the file in write mode 
with open("business_expenses.csv","w") as file:

        # I wrote the column headings into the CSV file
        #\n moves the cursor to the next line
        file.write("Expense Name,Category,Amount\n")

        #I used a for loop to save each expense record into the CSV file
        for expense in expenses:

            #I wrote the expense name. category and amount into the CSV file
            # I converted the amount to text using str()
            # Commas separate the different columns
            file.write(
                expense["name"]
                + ","
                + expense["category"]
                + ","
                +
                str(expense["amount"])
                + "\n"
                )
# I displayed a massage to confirm that the CSV file was created
print("\nExpense data saved to business_expenses.csv")

                            
