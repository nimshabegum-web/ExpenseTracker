import csv, os

FILE = "expenses.csv"

def init():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            csv.writer(f).writerow(["Category", "Amount", "Description"])

def add_expense():
    cat = input("Category: ").strip()
    if not cat: return print("❌ Empty category!")
    try: amt = float(input("Amount: ").strip())
    except: return print("❌ Invalid amount!")
    desc = input("Description: ").strip()
    with open(FILE, "a", newline="") as f:
        csv.writer(f).writerow([cat, f"{amt:.2f}", desc])
    print("✅ Added!")

def read():
    return list(csv.reader(open(FILE)))[1:] if os.path.exists(FILE) else []

def view():
    rows = read()
    if not rows: return print("No expenses.")
    print("\n--- Expenses ---")
    for c, a, d in rows: print(f"{c}: ₹{a} ({d})")
    print(f"\nTotal: ₹{sum(float(a) for _, a, _ in rows):.2f}")

def summary():
    rows = read()
    if not rows: return print("No data.")
    s = {}
    for c, a, _ in rows: s[c] = s.get(c, 0) + float(a)
    print("\n--- Summary ---")
    for c, v in s.items(): print(f"{c}: ₹{v:.2f}")
    print(f"Total: ₹{sum(s.values()):.2f}")

def main():
    init()
    while True:
        print("\n1.Add  2.View  3.Summary  4.Exit")
        ch = input("Choice: ").strip()
        if ch == "1": add_expense()
        elif ch == "2": view()
        elif ch == "3": summary()
        elif ch == "4": return print("✅ Bye!")
        else: print("❌ Invalid!")

if __name__ == "__main__": main()
