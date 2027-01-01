while True:
     print("\\n1. Add 2. Subtract 3. Multiply 4. Exit")
     choice = input("Choose: ")
     if choice == "4":
         print("Exiting calculator")
         break
     if choice not in ("1", "2", "3"):
         print("Invalid choice")
         continue
     a = float(input("First number: "))
     b = float(input("Second number: "))
     if choice == "1":
         print("Result:", a + b)
     elif choice == "2":
         print("Result:", a - b)
     else:
         print("Result:", a * b)