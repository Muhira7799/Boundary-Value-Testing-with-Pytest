# Falco Ledger Payout Testing 

## About This Project

This project focuses on testing a simple **ledger payout system** using Python and the **Pytest** framework.

The main goal of this project is to verify that payout transactions work correctly under different conditions, including successful transactions, invalid inputs, insufficient funds, and boundary cases.

The tests were designed to ensure that the system follows the defined payout rules and handles unexpected inputs safely.

## Technologies Used

* Python 3
* Pytest
* VS Code
* Git & GitHub

## Project Function

The main function:

```python
apply_ledger_payout(account_balance, payout_value, high_tier_multiplier=False)
```

This function:

* Processes payout requests.
* Updates account balance after successful payouts.
* Applies a 10% bonus for high-tier accounts.
* Validates payout limits.
* Handles invalid transaction values.

## Payout Rules

| Rule               | Condition                    | Result                 |
| ------------------ | ---------------------------- | ---------------------- |
| Minimum payout     | Value must be greater than 0 | Reject invalid input   |
| Maximum payout     | Cannot exceed 10,000         | Reject invalid input   |
| Insufficient funds | Balance lower than payout    | Return error           |
| High-tier account  | Adds 10% bonus               | Increase payout amount |
| Valid transaction  | All conditions passed        | Approve payout         |

## Test Scenarios

### 1. Standard Payout Test

Checks a normal payout transaction.

Example:

```
Balance: 8000
Payout: 2000

Expected:
Status: APPROVED
New balance: 6000
```

---

### 2. High-Tier Payout Test

Checks that high-tier users receive a 10% bonus.

Example:

```
Balance: 9000
Payout: 3000

Expected:
Payout disbursed: 3300
```

---

### 3. Insufficient Funds Test

Checks that the system prevents payouts greater than the available balance.

Example:

```
Balance: 400
Payout: 800

Expected:
ERROR_INSUFFICIENT_LEDGER_FUNDS
```

---

### 4. Boundary Value Testing

The project applies Boundary Value Analysis by testing important limits:

| Test Case         | Input | Expected Result |
| ----------------- | ----- | --------------- |
| Lower boundary    | 0     | ValueError      |
| Negative value    | -50   | ValueError      |
| Valid upper limit | 10000 | Approved        |
| Above upper limit | 12000 | ValueError      |

## Running the Tests

Install Pytest:

```bash
pip install pytest
```

Run the tests:

```bash
pytest -v
```

## Test Results

The screenshot below shows the successful execution of all test cases:

![Pytest Results](images/ootcome.png)

## Learning Outcomes

Through this project, I learned how to:

* Write automated tests using Pytest
* Test Python functions with different scenarios
* Apply boundary value analysis
* Handle exceptions using `pytest.raises`
* Validate business logic in software systems

