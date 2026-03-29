expenses = []

def add_expense():
    name = input("Kharcha kya tha? (e.g. lunch, transport): ")
    amount = float(input("Kitne rupees? "))
    expenses.append({"name": name, "amount": amount})
    print(f"✅ {name} - Rs.{amount} add ho gaya!")

def show_expenses():
    if len(expenses) == 0:
        print("❌ Abhi koi kharcha add nahi kiya!")
        return
    print("\n📋 Aapke Kharchay:")
    print("=" * 30)
    total = 0
    for i, expense in enumerate(expenses, 1):
        print(f"{i}. {expense['name']} - Rs.{expense['amount']}")
        total += expense['amount']
    print("=" * 30)
    print(f"💰 Total Kharcha: Rs.{total}")

def main():
    print("💰 Expense Tracker")
    print("=" * 30)
    while True:
        print("\n1. Kharcha Add Karo")
        print("2. Sab Kharchay Dekho")
        print("3. Bahar Jao")
        choice = input("\nOption chunoo (1/2/3): ")
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            print("👋 Allah Hafiz!")
            break
        else:
            print("❌ Galat option! 1, 2 ya 3 likho")

main()
