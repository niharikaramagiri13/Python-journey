#Nested Conditionals.
# we can place an if statement inside another if or else block to check secondary conditions
has_ticket = True
age = 16
if has_ticket:
    if age >= 18:
        print("Enter main hall.")
    else:
        print("Enter youth section.")