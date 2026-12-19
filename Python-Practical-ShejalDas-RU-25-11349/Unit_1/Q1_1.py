# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 1 | Question: 1.1
# Menu-driven number theory and pattern suite

while True:
    print("\n1.Prime check and factors  2.Armstrong and palindrome")
    print("3.GCD and LCM  4.Numeric pyramid  5.Future option  0.Exit")
    choice = input("Enter choice: ").strip()

    if choice == "0":
        break
    elif choice == "1":
        n = int(input("Enter a positive integer: "))
        if n <= 0:
            print("Enter a positive number.")
            continue
        factors = [i for i in range(1, n + 1) if n % i == 0]
        prime = n > 1 and len(factors) == 2
        print("Factors:", factors, "| Prime:", prime)
    elif choice == "2":
        n = int(input("Enter a non-negative integer: "))
        s = str(n)
        armstrong = sum(int(d) ** len(s) for d in s) == n
        palindrome = s == s[::-1]
        print("Armstrong:", armstrong, "| Palindrome:", palindrome)
    elif choice == "3":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        x, y = abs(a), abs(b)
        while y:
            x, y = y, x % y
        gcd = x
        lcm = 0 if a == 0 or b == 0 else abs(a * b) // gcd
        print("GCD:", gcd, "| LCM:", lcm)
    elif choice == "4":
        rows = int(input("Number of rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    elif choice == "5":
        pass
        print("This option is reserved for future use.")
    else:
        print("Invalid choice. Try again.")
        continue
