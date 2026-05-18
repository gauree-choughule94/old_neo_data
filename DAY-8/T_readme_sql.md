## T-SQL

-T-SQL is a procedural language used by Microsoft in SQL Server. 
-It adds declared variables, transaction control, error and exception handling, and row processing to SQL. 
-The syntax of the T-SQL is distinct from PL-SQL. However, it has the same functionality and gives similar results to other languages.

## Features of T-SQL

T-SQL provides some unique features to the users.

-T-SQL has a BULK INSERT statement that allows users to import a file into the database table or view in a user-specified format.
-T-SQL provides various support functions for string processing and data processing.

### Types of Function in T-SQL

There are four types of functions in T-SQL.

1. Aggregate Functions: It operates on a collection of values but returns a single value.
2. Ranking Function: It returns a ranking value for each partitioning row.
<!-- 3. Rowset Functions: It returns an object that can be used in a place of table reference in the SQL statement. -->
4. Scalar Functions: It operates on a single value and returns a single value.

## 
CREATE TABLE employees

( employee_id INT NOT NULL,

  last_name VARCHAR(50) NOT NULL,

  first_name VARCHAR(50),

  city VARCHAR(50)

);
##
INSERT INTO employees

(employee_id, last_name, first_name)

VALUES

(01, 'Jack', 'Brown');
## 
SELECT * FROM table_name;
##
1. Data definition language used to create, drop, alter, and truncate in database.
2. Data manipulation language used to insert, update and delete data in the database.
3. Data control language used for Revoke and grant data.*****************************************
4. Transaction control language used for commit, and rollback data.**************************

## T-SQL (Transact-SQL) is an extension of SQL developed by Microsoft for use with SQL Server. It includes additional features such as:

1. Procedural Programming: T-SQL supports variables, loops, and conditional statements.
2. Error Handling: Includes TRY...CATCH blocks for managing errors.
3. Built-in Functions: Offers additional functions and system stored procedures beyond standard SQL.

## T-SQL Functions

SQL Server. It includes additional functions and capabilities not found in standard SQL. Some key T-SQL functions include:

GETDATE(): Returns the current date and time.
DATEADD(): Adds a specified time interval to a date.
DATEDIFF(): Returns the difference between two dates.
ISNULL(): Replaces NULL with a specified value.
ROW_NUMBER(): Assigns a unique sequential integer to rows within a partition of a result set.

## Difference between SQL and T-SQL

Stands for	        Structured Query Language	                Transact Structured Query Language
Developed by	    IBM	                                        Microsoft
Definition	        Used for querying and managing data in relational databases	
                                                                Extension of SQL used for creating applications and adding business logic in SQL Server
Basic Type	        Non-procedural/Declarative language	        Procedural language
Feature	            Open-source and widely used across different database systems	
                                                                Proprietary standard owned by Microsoft and specific to SQL Server
Embed	            Can be embedded into T-SQL	                Cannot be embedded into SQL
Query Language	    General query language for data manipulation	
                                                                Extension of SQL with additional functionality for Microsoft SQL Server
Operations	        Handles DML (Data Manipulation Language) and DDL (Data Definition Language) operations	
                                                                Supports procedural code blocks for functions and procedures
Execution	        Executes a single statement	                Executes as a whole block
Interaction 	    Interaction with Database Server	        No direct interaction with database server
Commands,Functions	Uses standard SQL commands like INSERT, SELECT, UPDATE, DELETE, CREATE	
                                                                Includes special functions and additional capabilities not present in standard SQL

| **Aspect**         | **SQL (Standard)**                                                      | **T-SQL (SQL Server)**                                                                                                                                  |
| ------------------ | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Scope**          | ANSI/ISO standard, used in most RDBMS (Oracle, MySQL, PostgreSQL, etc.) | Microsoft-specific extension for SQL Server                                                                                                             |
| **Purpose**        | Data querying & manipulation (`SELECT`, `INSERT`, `UPDATE`, `DELETE`)   | Everything in SQL **plus** procedural programming, transactions, error handling                                                                         |
| **Extra Features** | Basic operations only                                                   | Control-of-flow (`IF`, `WHILE`, `CASE`), Variables (`DECLARE`), Functions (`LEN`, `GETDATE`), Error handling (`TRY…CATCH`), Stored procedures, Triggers |
| **Portability**    | Portable across databases                                               | Not portable (vendor-specific)                                                                                                                          |

## variable

DECLARE @DeptId INT = 10;      ###################

SELECT first_name, last_name
FROM employees
WHERE department_id = @DeptId;

##  What is the use of TRY…CATCH in T-SQL?

It is used for error handling. Example:
##
BEGIN TRY
    INSERT INTO employees VALUES (1, 'John');
END TRY
BEGIN CATCH
    SELECT ERROR_MESSAGE() AS ErrorMessage;
END CATCH;

##  What are control-of-flow statements in T-SQL?

They are commands to control program execution:

IF…ELSE

WHILE

BEGIN…END

CASE

GOTO

## What are common system functions in T-SQL?

GETDATE() → current date/time

LEN() → length of a string

CAST() / CONVERT() → type conversions

ISNULL() → replace NULLs

## Rowset Functions [👉 Used to query external data sources. Example (ad-hoc import from CSV/Excel):]

Return a set of rows (like a table). Common examples:

OPENQUERY

OPENROWSET

OPENDATASOURCE

## 
SELECT *
FROM OPENROWSET(
    'MSDASQL',
    'Driver={SQL Server};Server=ServerName;Trusted_Connection=yes;',
    'SELECT employee_id, name FROM hr_database.dbo.employees'
);

## 
SELECT GETDATE() AS current_datetime;

## -- Add 10 days to current date
SELECT DATEADD(DAY, 10, GETDATE()) AS new_date;

## -- Days between hire_date and today
SELECT employee_id,
       DATEDIFF(DAY, hire_date, GETDATE()) AS days_worked
FROM employees;

## -- Replace NULL commission with 0
SELECT employee_id, ISNULL(commission, 0) AS commission_fixed
FROM employees;

## -- Find length of employee names
SELECT name, LEN(name) AS name_length
FROM employees;

## -- Cast salary as VARCHAR
SELECT CAST(salary AS VARCHAR(20)) AS salary_text
FROM employees;

-- Convert date format
SELECT CONVERT(VARCHAR(10), GETDATE(), 103) AS formatted_date; -- dd/MM/yyyy

## if-else

DECLARE @salary INT = 5000;

IF @salary > 3000
    PRINT 'High Salary';
ELSE
    PRINT 'Low Salary';

## while

DECLARE @i INT = 1;

WHILE @i <= 5
BEGIN
    PRINT 'Loop iteration: ' + CAST(@i AS VARCHAR);
    SET @i = @i + 1;
END;

## begin-end
BEGIN
    UPDATE employees SET bonus = 1000 WHERE department_id = 10;
    PRINT 'Bonus updated for department 10';
END;

## case [CASE expression must always end with END]

SELECT name,
       salary,
       CASE
            WHEN salary > 10000 THEN 'High'
            WHEN salary BETWEEN 5000 AND 10000 THEN 'Medium'
            ELSE 'Low'
       END AS salary_category
FROM employees;

## goto [control-of-flow statement that jumps execution to a label inside the same batch, stored procedure, or trigger]

GOTO label_name;

label_name:
    -- SQL statements

****************************************************
DECLARE @counter INT = 1;

PRINT 'Start';
IF @counter = 1
    GOTO jump_here;

PRINT 'This will be skipped';

jump_here:
PRINT 'This is the jump location';

## 🔹 When to use?

✅ Rarely — mostly for:

Error handling in old legacy T-SQL code (before TRY...CATCH).

Quick jumps in stored procedures or triggers.

❌ Not recommended in modern SQL because it makes code harder to read and maintain (like goto in other programming languages). Prefer IF…ELSE, WHILE, or TRY…CATCH.