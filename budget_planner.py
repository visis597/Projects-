"""
Budget Planner / Planificador de presupuesto
-------------------------------------------------
Splits your monthly income into 3 buckets:
  - Needs       (rent, food, loan, gas...)
  - Investing   (VOO / VTI on IBKR)
  - Savings     (emergency fund + travel fund)

Divide tu ingreso mensual en 3 categorias:
  - Necesidades / Inversion / Ahorro
"""


def get_positive_number(prompt):
    """Ask for a number and repeat until it's valid and >= 0.
    Pide un numero y repite hasta que sea valido y >= 0."""
    while True:
        raw = input(prompt)
        try:
            value = float(raw)
        except ValueError:
            print("  -> Please enter a number, e.g. 1780")
            continue
        if value < 0:
            print("  -> The number can't be negative.")
            continue
        return value


def get_allocations():
    """Return the 3 percentages. Default 50/20/30, or let the user customize.
    Devuelve los 3 porcentajes. Por defecto 50/20/30 o personalizado."""
    choice = input("\nUse default split 50% Needs / 20% Investing / 30% Savings? (y/n): ").strip().lower()
    if choice == "y" or choice == "":
        return {"Needs": 50, "Investing": 20, "Savings": 30}

    while True:
        needs = get_positive_number("  % for Needs: ")
        invest = get_positive_number("  % for Investing: ")
        savings = get_positive_number("  % for Savings: ")
        total = needs + invest + savings
        if total == 100:
            return {"Needs": needs, "Investing": invest, "Savings": savings}
        print(f"  -> Percentages add up to {total}, they must add up to 100. Try again.")


def get_expenses():
    """Let the user type expenses one by one. Returns a dict {name: amount}.
    Permite ingresar gastos uno por uno. Devuelve un diccionario."""
    expenses = {}
    print("\nEnter your expenses one by one. Type 'done' when finished.")
    while True:
        name = input("  Expense name (or 'done'): ").strip()
        if name.lower() == "done":
            break
        if name == "":
            print("  -> Name can't be empty.")
            continue
        amount = get_positive_number(f"  Amount for '{name}': $")
        expenses[name] = amount
    return expenses


def build_plan(income, allocations):
    """Turn percentages into dollar targets for each bucket.
    Convierte los porcentajes en montos en dolares."""
    plan = {}
    for bucket, percent in allocations.items():
        plan[bucket] = income * percent / 100
    return plan


def print_report(income, plan, expenses):
    """Print a clean summary comparing targets vs real expenses.
    Imprime un resumen: metas vs gastos reales."""
    total_expenses = sum(expenses.values())
    needs_target = plan["Needs"]
    difference = needs_target - total_expenses

    print("\n" + "=" * 42)
    print("          MONTHLY BUDGET REPORT")
    print("=" * 42)
    print(f"Income:                 ${income:,.2f}")
    print("-" * 42)
    for bucket, amount in plan.items():
        print(f"{bucket:<12} target:    ${amount:,.2f}")
    print("-" * 42)
    print("Your expenses (Needs):")
    for name, amount in expenses.items():
        print(f"  {name:<18} ${amount:,.2f}")
    print(f"{'Total expenses':<22} ${total_expenses:,.2f}")
    print("-" * 42)
    if difference >= 0:
        print(f"OK - Under your Needs budget by ${difference:,.2f}")
    else:
        print(f"WARNING - Over your Needs budget by ${abs(difference):,.2f}")
    print("=" * 42)


def main():
    print("=== BUDGET PLANNER / PLANIFICADOR ===")
    income = get_positive_number("Monthly income / Ingreso mensual: $")
    allocations = get_allocations()
    plan = build_plan(income, allocations)
    expenses = get_expenses()
    print_report(income, plan, expenses)


if __name__ == "__main__":
    main()
