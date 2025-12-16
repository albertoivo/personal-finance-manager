# Personal Finance Manager — Design Patterns Project

This project is a hands-on exercise in applying Object-Oriented Design Patterns to build a simplified personal finance manager.
You will implement and extend starter code to add functionality such as tracking transactions, adapting external data, observing balance changes, and ensuring proper architectural patterns.

## Getting Started

### Dependencies

Make sure you have python version >= 3.10.x installed on your computer. 


### Installation

1. Clone the repo:

```
bash
git clone https://github.com/udacity/cd14600-project-starter.git
cd cd14600-project-starter/starter
```

2. Run the Program: 
```
python main.py
```

## Testing

This project uses Python’s built-in unittest framework.

To run all tests:

```
python -m unittest discover
```

To run a single test file:
```
python -m unittest balance/test_balance_observer.py
```

### Break Down Tests

- test_balance.py → Verifies correct implementation of the Singleton Balance class.
- test_transaction.py → Confirms transactions update balances correctly.
- test_transaction_adapter.py → Ensures external income data is correctly adapted into Transaction objects.
- test_balance_observer.py → Validates that low-balance alerts are triggered at the correct threshold.

## Project Instructions

1. Implement Singleton Balance Class – Ensure only one balance object exists throughout the app.
2. Complete Transaction Class – Handle income and expense transactions.
3. Implement Adapter Pattern – Adapt external freelance income data into internal Transaction objects.
4. Implement Observer Pattern – Create a low balance observer that triggers an alert when funds drop too low.
5. Add Unit Tests – Write tests for all implemented functionality.
6. Choose and Implement a Fourth Pattern – Pick one additional design pattern (e.g., Strategy, Command, Decorator, etc.) and integrate it into your project.
7. Provide a Reflection – Add a short write-up in your repo (README or separate file) explaining your design choices.

## Design Patterns Implemented

This project demonstrates the following design patterns:

### 1. Singleton Pattern
**Location:** `balance/balance.py` - `Balance` class

**Purpose:** Ensures only one instance of the Balance class exists throughout the application, maintaining a single source of truth for the account balance.

**Implementation:** The Balance class uses a class variable `_instance` and a class method `get_instance()` to control instantiation. Direct instantiation via `__init__` is prevented by raising an exception.

### 2. Observer Pattern
**Location:** `balance/balance_observer.py` - `IBalanceObserver`, `LowBalanceAlertObserver`, `PrintObserver`

**Purpose:** Allows multiple observers to monitor balance changes and react accordingly without tight coupling.

**Implementation:** The Balance class maintains a list of observers and notifies them via the `_notify_observers()` method whenever a transaction is applied. Observers implement the `IBalanceObserver` interface with an `update()` method.

### 3. Adapter Pattern
**Location:** `transaction/transaction_adapter.py` - `TransactionAdapter` class

**Purpose:** Converts external transaction data (like `ExternalFreelanceIncome`) into the internal `Transaction` format, allowing integration with third-party systems.

**Implementation:** The TransactionAdapter wraps external transaction objects and provides a `to_transaction()` method that maps external fields to the internal Transaction structure.

### 4. Enum Pattern (Type-Safe Enum)
**Location:** `transaction/transaction_category.py` - `TransactionCategory` class

**Purpose:** Provides a type-safe way to represent transaction categories, preventing invalid category values and improving code maintainability.

**Implementation:** Uses Python's `Enum` class to define a fixed set of transaction types (INCOME and EXPENSE). This ensures that only valid categories can be assigned to transactions, eliminating magic strings and providing better IDE support and type safety.

**Benefits:**
- Prevents typos and invalid category values
- Provides autocomplete support in IDEs
- Makes code more readable and self-documenting
- Enables exhaustive pattern matching in conditionals
- Used throughout the codebase in `Transaction`, `Balance.apply_transaction()`, and `TransactionAdapter`

### 5. Factory Method Pattern
**Location:** `transaction/transaction_factory.py` - `TransactionFactory` class

**Purpose:** Provides a centralized way to create Transaction objects, encapsulating the creation logic and eliminating the need to specify transaction categories directly.

**Implementation:** The TransactionFactory class provides static methods `create_income()` and `create_expense()` that return properly configured Transaction objects. This simplifies transaction creation and makes the code more readable.

**Benefits:**
- Simplifies transaction creation with intuitive method names
- Encapsulates the Transaction construction logic
- Reduces code duplication by centralizing object creation
- Makes it easy to modify transaction creation logic in one place
- Improves code readability in client code (e.g., `TransactionFactory.create_income(100)` vs `Transaction(100, TransactionCategory.INCOME)`)

## Design Pattern Reflection

### Why These Patterns Were Chosen

**Singleton Pattern** was chosen for the Balance class because a personal finance application should maintain exactly one source of truth for the account balance. Having multiple Balance instances could lead to inconsistent state and make it difficult to track the actual financial position. This pattern ensures data integrity and prevents synchronization issues.

**Observer Pattern** was selected to implement the alert system because it provides loose coupling between the balance tracking and notification logic. This allows us to easily add new types of observers (email alerts, SMS notifications, logging, etc.) without modifying the Balance class. The pattern follows the Open/Closed Principle - open for extension, closed for modification.

**Adapter Pattern** was necessary because real-world applications often need to integrate with external systems that have different data formats. Rather than forcing external systems to match our internal structure (or vice versa), the Adapter pattern allows seamless integration while keeping our core Transaction model clean and independent of external dependencies.

**Enum Pattern** was chosen to enforce type safety for transaction categories. Without it, we would need to use string literals ("income", "expense"), which are error-prone and difficult to refactor. The Enum provides compile-time safety, prevents invalid values, and makes the code more maintainable and self-documenting.

**Factory Method Pattern** was chosen to simplify and centralize the creation of Transaction objects. Instead of requiring client code to know about TransactionCategory and construct transactions directly, the factory provides intuitive methods like `create_income()` and `create_expense()`. This encapsulates the creation logic and makes the code more readable and maintainable.

### Trade-offs and Challenges

**Singleton Pattern Trade-offs:**
- **Challenge:** Testing becomes more complex because the singleton state persists between tests. We addressed this by implementing a `reset()` method to clear state between test cases.
- **Trade-off:** Global state can make the application harder to reason about in larger systems. However, for a finance manager with a single account, this trade-off is acceptable and the pattern simplifies the architecture.

**Observer Pattern Trade-offs:**
- **Challenge:** Managing the order of observer notifications can be tricky. In our case, we wanted the PrintObserver to show updates before the LowBalanceAlertObserver, which we controlled through registration order.
- **Trade-off:** Memory leaks can occur if observers aren't properly unregistered. We mitigated this by keeping the observer list simple and tied to the Balance lifecycle.

**Adapter Pattern Trade-offs:**
- **Challenge:** Determining which attributes to map from external sources. The `ExternalFreelanceIncome` has fields like `invoice_id` and `description` that aren't used in the internal Transaction model.
- **Trade-off:** The adapter adds an extra layer of indirection, which can make debugging slightly more complex. However, this is outweighed by the flexibility to integrate with multiple external systems.

**Enum Pattern Trade-offs:**
- **Challenge:** Python's Enum requires importing from the enum module and is more verbose than simple strings.
- **Trade-off:** Adding new transaction categories requires modifying the Enum class, which could break existing code if not handled carefully. However, this is actually a benefit as it forces developers to explicitly handle new cases.

**Factory Method Pattern Trade-offs:**
- **Challenge:** Adding another layer of abstraction for simple object creation might seem unnecessary for small projects.
- **Trade-off:** The factory hides the Transaction constructor details, which could make it less obvious what parameters a Transaction requires. However, this is mitigated by the self-documenting method names and simplifies the client code significantly.

### Lessons Learned

The combination of these five patterns creates a robust, maintainable architecture. The Singleton ensures data consistency, the Observer pattern provides flexibility for notifications, the Adapter enables external integrations, the Enum enforces type safety, and the Factory Method simplifies object creation. Each pattern addresses a specific concern while working together harmoniously in the overall system design.

## Built With

* [Python](https://www.python.org/) – Main programming language
* [unittest](https://docs.python.org/3/library/unittest.html) – Testing framework
* [PEP8](https://peps.python.org/pep-0008/) – Style guide for Python code

## License

[License](LICENSE.txt)
