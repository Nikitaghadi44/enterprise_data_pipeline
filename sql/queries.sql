CREATE DATABASE IF NOT EXISTS project_db;
USE project_db;

SELECT COUNT(*) AS total_employees FROM employee_data;
SELECT AVG(salary_after_bonus) AS avg_salary FROM employee_data;
SELECT department, AVG(salary_after_bonus) AS avg_salary, COUNT(emp_id) AS total_employees FROM employee_data GROUP BY department;
SELECT * FROM employee_data WHERE cpu_usage > 80;