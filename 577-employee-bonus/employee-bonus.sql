# Write your MySQL query statement below
SELECT 
    name,
    (SELECT bonus FROM Bonus WHERE Bonus.empId = Employee.empId) AS bonus
FROM 
    Employee
WHERE 
    empId NOT IN (
        SELECT empId 
        FROM Bonus 
        WHERE bonus >= 1000
    );
