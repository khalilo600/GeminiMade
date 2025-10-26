-- Advanced Queries

-- 8. User-Defined Function (UDF): Create a function that takes an employee's ID and returns their full name
CREATE FUNCTION GetEmployeeFullName (employeeId INT)
RETURNS VARCHAR(100)
DETERMINISTIC
BEGIN
    DECLARE fullName VARCHAR(100);
    SELECT CONCAT(first_name, ' ', last_name) INTO fullName
    FROM employees
    WHERE employee_id = employeeId;
    RETURN fullName;
END;
