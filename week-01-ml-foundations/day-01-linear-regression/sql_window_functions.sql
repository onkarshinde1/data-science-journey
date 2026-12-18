-- Practice table
CREATE TABLE employees (
  id INT, name VARCHAR(20), dept VARCHAR(20), salary INT
);
INSERT INTO employees VALUES
  (1, 'Aarav', 'Sales', 50000),
  (2, 'Meera', 'Sales', 60000),
  (3, 'Rohan', 'Sales', 60000),
  (4, 'Priya', 'IT',    70000),
  (5, 'Karan', 'IT',    55000),
  (6, 'Anaya', 'IT',    70000);

-- Q1: ROW_NUMBER ranking per dept by salary
SELECT name, dept, salary,
  ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC) AS rn
FROM employees;

-- Q2: RANK (ties share rank, next number skipped)
SELECT name, dept, salary,
  RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS rnk
FROM employees;

-- Q3: DENSE_RANK (ties share rank, next number NOT skipped)
SELECT name, dept, salary,
  DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS drnk
FROM employees;

-- Q4: Top earner(s) per dept, ties included
SELECT name, dept, salary FROM (
  SELECT name, dept, salary,
    RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS rnk
  FROM employees
) t WHERE rnk = 1;

-- Q5: Salary vs dept average
SELECT name, dept, salary,
  salary - AVG(salary) OVER (PARTITION BY dept) AS diff_from_avg
FROM employees;
