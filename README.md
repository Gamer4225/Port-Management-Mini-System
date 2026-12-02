# Port Management System

A Python and MySQL command-line project for maintaining cargo quantities at a port and demonstrating a basic ship-radar simulation.

## Project overview

The **Port Management System** is a menu-driven application written in Python. It connects to a MySQL database named `portmanagement` and provides three main operations:

1. **Import cargo** – records incoming cargo and increases the stored quantity of recognized products.
2. **Export cargo** – records outgoing cargo and decreases the stored quantity of recognized products.
3. **Radar simulation** – generates sample ship details, displays them, and can estimate the time for selected incoming ships to reach the port based on their recorded distance and speed.

Users first create an account or log in. After a successful login, they can access the port-management menu.

> **Project scope:** This is an educational, console-based simulation. The radar data is generated randomly; the program does not connect to real ships, GPS, AIS, or physical radar equipment.

## Main features

### 1. Account creation and login

- `Signin()` asks for a username and numeric password, then inserts the credentials into the MySQL `id` table.
- `Login()` asks for the credentials and checks the database before allowing access to the main menu.
- The PDF's sample output shows account records stored in the `id` table.

**Important implementation note:** The current login code checks whether the username exists and whether the password exists, but it does not verify that both values belong to the same database row. This should be corrected before the program is used beyond a classroom demonstration. Passwords are also stored as plain numeric values rather than securely hashed passwords.

### 2. Cargo import

The `Import()` function:

1. Asks for the country from which the cargo arrived.
2. Collects the names and quantities of the cargo items. Quantities are entered in tonnes.
3. Separates recognized items into three categories:
   - **Liquid cargo:** examples include crude oil, CNG, PNG, LPG, and several edible oils.
   - **Raw cargo:** examples include coal, wood, coke, uranium, iron ore, copper, gold, and other raw materials.
   - **Container cargo:** examples include meat, seafood, dairy, cereals, fruit, vegetables, electrical appliances, machines, and medicine.
4. Looks up the product names in the corresponding MySQL tables.
5. Adds the entered quantities to the existing quantities for matching products.

The import function therefore represents incoming goods being added to the port's inventory.

### 3. Cargo export

The `Export()` function follows a similar process for outgoing goods:

1. Asks for the state from which the products are being sent.
2. Collects product names and quantities in tonnes.
3. Categorizes the products as liquid, raw, or container cargo.
4. Finds matching products in the relevant database tables.
5. Subtracts the entered quantities from the stored quantities.

The export function represents goods leaving the port and reduces the recorded inventory.

**Important implementation note:** The current code does not check whether sufficient stock is available before subtracting a quantity. It may therefore allow a negative stored quantity. The origin/destination details are collected but are not saved in a shipment-history table.

### 4. Radar simulation

The `Radar()` function creates a temporary `Radar` table and generates the requested number of sample ship records.

Each generated record contains:

| Field | Meaning |
|---|---|
| `ShipNo` | Random three-digit ship number; used as the primary key |
| `Distance` | Random distance value from 1 to 1000 |
| `Direction` | Random compass direction: N, S, E, W, NE, NW, SE, or SW |
| `Speed` | Random speed value from 0 to 35 |
| `Trade` | Randomly assigned `Import` or `Export` |

The function displays the generated records. If the user chooses to check arrival time, it asks for a minimum and maximum distance and selects incoming (`Import`) ships within that range. It calculates:

`Time = Distance / Speed`

The temporary `Radar` table is then dropped, whether or not the time calculation is requested.

**Important implementation note:** The generated values are simulated, not live vessel data. The code does not define physical units for distance or speed, so the calculated time is only a demonstration. A generated speed can be zero, which can cause a division-by-zero error. The random three-digit ship number can also collide with another generated number.

## Technology used

- **Python 3** – application logic, functions, menus, input handling, and random sample-data generation.
- **MySQL** – persistent storage for user credentials and cargo quantities.
- **`mysql-connector-python`** – Python package used to connect to MySQL.
- **Python `random` module** – generates sample radar records.

## Project structure

The supplied source is a single Python file:

```text
Port-Management/
├── Project- Port Management 1.py
└── README.md
```

The MySQL database is maintained separately by the MySQL server:

```text
portmanagement
├── id
├── liquidcargo
├── rawcargo
└── containercargo
```

The `Radar` table is created when the Radar option runs and is dropped at the end of that function.

## Database requirements

Create a MySQL database named `portmanagement` and prepare these tables before running the program.

The source code expects the following columns:

| Table | Required columns | Purpose |
|---|---|---|
| `id` | `Username`, `Password` | Stores account credentials |
| `liquidcargo` | `Name`, `Quantity` | Stores liquid-cargo inventory |
| `rawcargo` | `Name`, `Quantity` | Stores raw-cargo inventory |
| `containercargo` | `Name`, `Quantity` | Stores container-cargo inventory |

The cargo tables should contain the product names recognized by the program, with an initial numeric quantity for each product. The program updates existing matching rows; it does not automatically insert a new product if its name is missing from the relevant table.

Example starter schema (adapt column types and constraints to your MySQL version and requirements):

```sql
CREATE DATABASE IF NOT EXISTS portmanagement;
USE portmanagement;

CREATE TABLE IF NOT EXISTS id (
    Username VARCHAR(100) PRIMARY KEY,
    Password INT NOT NULL
);

CREATE TABLE IF NOT EXISTS liquidcargo (
    Name VARCHAR(100) PRIMARY KEY,
    Quantity DECIMAL(12, 2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS rawcargo (
    Name VARCHAR(100) PRIMARY KEY,
    Quantity DECIMAL(12, 2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS containercargo (
    Name VARCHAR(100) PRIMARY KEY,
    Quantity DECIMAL(12, 2) NOT NULL DEFAULT 0
);
```

This schema creates the required table structure, but you must also insert the product names that the program supports into the three cargo tables. The project PDF's database screenshots (pages 9–10) show example records and quantities for these tables, as well as sample user records in `id`.

## Setup and installation

### Prerequisites

- Python 3 installed.
- MySQL Server installed and running.
- A MySQL database named `portmanagement`.
- The four required persistent tables created and populated with the supported cargo names.

### 1. Install the Python dependency

```bash
python -m pip install mysql-connector-python
```

### 2. Configure the database connection

The supplied source currently connects using:

```python
con = mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
    database='portmanagement'
)
```

Make sure the MySQL username and password match your local MySQL configuration. For safer use, do not keep real database credentials directly in source code; read them from environment variables or a configuration file that is not committed to version control.

### 3. Create and populate the database

Run the SQL setup in the previous section, then insert the supported product names into their correct cargo tables. The product spelling must match the names used in the Python code. For example, `Crude Oil` and `Electrical appliances` must be entered consistently.

### 4. Run the program

From the folder containing the Python file:

```bash
python "Project- Port Management 1.py"
```

## How to use the application

When the program starts, it displays:

```text
1. Signin
2. Login
```

- Select **1** to create an account.
- Select **2** to log in with an existing account.

After a successful login, the main menu appears:

```text
1 : Import
2 : Export
3 : Radar
4 : Exit
```

Choose an operation by entering its number. Select **4** to leave the port-management menu and return to the initial sign-in/login menu.

### Import workflow

Enter the country of origin, the number of product types, each product name and quantity in tonnes, and the destination states when prompted. The program updates the matching cargo quantities in MySQL.

### Export workflow

Enter the state of origin, the number of product types, each product name and quantity in tonnes, and the destination nations when prompted. The program subtracts matching quantities from MySQL.

### Radar workflow

Enter how many sample ships to generate. Review the displayed ship records. If desired, answer `Yes` when asked whether to calculate the time for incoming ships within a distance range, then enter the minimum and maximum distances.

## How the code is organized

| Function / section | Responsibility |
|---|---|
| MySQL connection | Opens a connection to the `portmanagement` database |
| `Signin()` | Creates a user record |
| `Login()` | Checks login details |
| `Import()` | Categorizes incoming goods and increases inventory |
| `Export()` | Categorizes outgoing goods and decreases inventory |
| `Radar()` | Creates, displays, filters, and removes simulated ship records |
| Main `while` loop | Displays the sign-in/login and application menus and dispatches the selected operation |

## Limitations and recommended improvements

The following points describe limitations visible in the supplied source code. They are not features that the current version already provides.

1. **Fix login validation:** Retrieve and compare the username and password from the same row. Use password hashing rather than storing passwords as plain values.
2. **Use parameterized SQL:** Replace SQL strings built with `.format()` with parameterized queries to reduce SQL-injection risk and quoting errors.
3. **Remove `eval()`:** The import and export functions use `eval(input(...))` for destination lists. Parse input safely instead, for example as comma-separated text.
4. **Validate cargo quantities:** Reject negative quantities and check that sufficient inventory exists before an export.
5. **Handle unknown products:** Report products that are not present in the relevant cargo table instead of silently leaving them unchanged.
6. **Validate radar calculations:** Prevent zero-speed division and handle duplicate generated ship numbers.
7. **Clarify measurement units:** Define the distance and speed units before presenting the calculated time as a real-world estimate.
8. **Preserve radar history if needed:** The current function drops the `Radar` table after each run. A permanent ship-log table would be needed to retain records.
9. **Record shipment details:** Store origin, destination, product, quantity, and transaction time if shipment tracking is required.
10. **Improve reliability:** Add exception handling, input validation, transaction handling, and guaranteed database-connection cleanup.

## Conclusion

The Port Management System demonstrates how Python can interact with a MySQL database to perform basic port-inventory operations. It brings together account creation and login, cargo classification, import and export quantity updates, and a simple random ship-radar simulation in one menu-driven application. It is a useful educational example of Python functions, loops, conditional logic, dictionaries, SQL queries, and database connectivity.

## Reference

This README is based on the supplied **`Project- Port Management 1.py`** source code and **`COMPUTER SCIENCE Project 2022-23.pdf`** project document. The PDF includes sample database contents and console outputs for sign-in, login, import, export, radar, and exit (pages 9–16).
