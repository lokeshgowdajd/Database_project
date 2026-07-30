--Write a SQL query to find the customer names and ID who not purchased any products
SELECT c.customerID, c.customerName
FROM customers c
LEFT JOIN OrderDetails o ON c.customerID = o.customerID
WHERE o.orderID IS NULL;


--write a SQL query to find name and ID who purchased laptop and the quantity of laptops purchased
    
SELECT c.CustomerName, c.CustomerID, o.Quantity
FROM Customers c
Join OrderDetails o ON c.CustomerID = o.CustomerID
where o.ProductName = 'Laptop';

SELECT c.CustomerName, c.CustomerID, o.Quantity
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
WHERE o.ProductName = 'Laptop'
GROUP BY c.CustomerName, c.CustomerID;

---write a SQL query to find the name and ID of customers who purchased more than 2 laptops and the total amount spent on laptops.
SELECT c.CustomerName, c.CustomerID, o.Quantity as TotalLaptopsPurchased, SUM(UnitPrice * Quantity) as TotalAmountSpent
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
WHERE o.ProductName = 'Laptop'
GROUP BY c.CustomerName, c.CustomerID
HAVING SUM(o.Quantity) > 2;

--Write a SQL query to find the name and ID of customers who placed order more than one and the total amount spent on each order, ordered by the total amount spent in descending order.
SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
HAVING COUNT(o.OrderID) > 1
ORDER BY TotalAmountSpent DESC;

--Write a SQL query to find the name and ID of customers who placed only one order and the total amount spent on that order.
SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
HAVING COUNT(o.OrderID) = 1;

--write a SQL query to find the name and ID of customers who placed orders on the same date and what is the product name and quantity purchased on that date
SELECT c.CustomerID, c.CustomerName, o.ProductName, o.Quantity, o.OrderDate
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
WHERE o.OrderDate IN (
    SELECT OrderDate
    FROM OrderDetails
    GROUP BY OrderDate
    HAVING COUNT(DISTINCT CustomerID) > 1
)
ORDER BY o.OrderDate, c.CustomerID;

---Find the top 3 customers based on total amount spent
SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
ORDER BY TotalAmountSpent DESC
LIMIT 3;

--Find the customer who placed the first order.
SELECT c.CustomerID, c.CustomerName, MIN(o.OrderDate) AS FirstOrderDate
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
ORDER BY FirstOrderDate ASC
LIMIT 1;

--Find the customer who placed the latest order.
SELECT c.CustomerID, c.CustomerName, MAX(o.OrderDate) AS LatestOrderDate
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
ORDER BY LatestOrderDate DESC
LIMIT 1;

--Find customers whose total spending is above the average spending of all customers
SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
HAVING TotalAmountSpent > (
    SELECT AVG(TotalAmountSpent)                                          --correlated subquery
    FROM (
        SELECT SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
        FROM Customers c
        JOIN OrderDetails o ON c.CustomerID = o.CustomerID
        GROUP BY c.CustomerID
    ) AS Subquery
);

-- Find the customer who has placed the maximum number of orders without using TOP, LIMIT, or window functions
SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName                               --correlated subquery
HAVING COUNT(o.OrderID) = (
    SELECT MAX(TotalOrders)
    FROM (
        SELECT COUNT(OrderID) AS TotalOrders
        FROM OrderDetails
        GROUP BY CustomerID
    ) AS Subquery
);

-- Find the customer who has placed the maximum number of orders using TOP, LIMIT
SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
ORDER BY TotalOrders DESC
LIMIT 1;


----------------------------
--Solving using CTEs
----------------------------

--Find the customer who has placed the maximum number of orders using Solve using CTEs
WITH CustomerOrderCounts AS (
    SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders
    FROM Customers c
    JOIN OrderDetails o ON c.CustomerID = o.CustomerID
    GROUP BY c.CustomerID, c.CustomerName
)
SELECT CustomerID, CustomerName, TotalOrders
FROM CustomerOrderCounts
WHERE TotalOrders = (SELECT MAX(TotalOrders) FROM CustomerOrderCounts);


--Find the customer who has spent the maximum amount using CTEs
WITH CustomerSpending AS (
    SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
    FROM Customers c
    JOIN OrderDetails o ON c.CustomerID = o.CustomerID
    GROUP BY c.CustomerID, c.CustomerName
)
SELECT CustomerID, CustomerName, TotalAmountSpent
FROM CustomerSpending
WHERE TotalAmountSpent = (SELECT MAX(TotalAmountSpent) FROM CustomerSpending);

--write a SQL query to find the name and ID of customers who purchased more than 2 laptops and the total amount spent on laptops using CTEs.
WITH LaptopPurchases AS (
    SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity) AS TotalLaptopsPurchased, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
    FROM Customers c
    JOIN OrderDetails o ON c.CustomerID = o.CustomerID
    WHERE o.ProductName = 'Laptop'
    GROUP BY c.CustomerID, c.CustomerName
)
SELECT CustomerID, CustomerName, TotalLaptopsPurchased, TotalAmountSpent
FROM LaptopPurchases
WHERE TotalLaptopsPurchased > 2;

--write a SQL query to find the name and ID of customers who placed order more than one and the total amount spent on each order, ordered by the total amount spent in descending order using CTEs.
WITH CustomerOrders AS (
    SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
    FROM Customers c
    JOIN OrderDetails o ON c.CustomerID = o.CustomerID
    GROUP BY c.CustomerID, c.CustomerName
)
SELECT CustomerID, CustomerName, TotalOrders, TotalAmountSpent
FROM CustomerOrders
WHERE TotalOrders > 1
ORDER BY TotalAmountSpent DESC;

--write a SQL query to find the name and ID of customers who placed only one order and the total amount spent on that order using CTEs.
WITH CustomerOrders AS (
    SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
    FROM Customers c
    JOIN OrderDetails o ON c.CustomerID = o.CustomerID
    GROUP BY c.CustomerID, c.CustomerName
)
SELECT CustomerID, CustomerName, TotalOrders, TotalAmountSpent
FROM CustomerOrders
WHERE TotalOrders = 1;

--write a SQL query to find the name and ID of customers who placed orders on the same date and what is the product name and quantity purchased on that date using CTEs.
WITH OrdersOnSameDate AS (
    SELECT o.OrderDate, o.ProductName, o.Quantity, c.CustomerID, c.CustomerName
    FROM OrderDetails o
    JOIN Customers c ON c.CustomerID = o.CustomerID
    WHERE o.OrderDate IN (
        SELECT OrderDate
        FROM OrderDetails
        GROUP BY OrderDate
        HAVING COUNT(DISTINCT CustomerID) > 1
    )
)
SELECT CustomerID, CustomerName, ProductName, Quantity, OrderDate
FROM OrdersOnSameDate   
where OrderDate IN (
    SELECT OrderDate
    FROM OrdersOnSameDate
    GROUP BY OrderDate
    HAVING COUNT(DISTINCT CustomerID) > 1
);

--write a SQL query to find the top 3 customers based on total amount spent using CTEs.
WITH CustomerSpending AS (
    SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
    FROM Customers c
    JOIN OrderDetails o ON c.CustomerID = o.CustomerID
    GROUP BY c.CustomerID, c.CustomerName
)
SELECT CustomerID, CustomerName, TotalAmountSpent
FROM CustomerSpending
ORDER BY TotalAmountSpent DESC
LIMIT 3;

-------------------------------------
--Solving using Window Functions
--------------------------------

---write a SQL query to find the top 3 customers based on total amount spent using Window Functions.
SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent,
       RANK() OVER (ORDER BY SUM(o.Quantity * o.UnitPrice) DESC) AS SpendingRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
ORDER BY TotalAmountSpent DESC
LIMIT 3;

---write a SQL query to find the customer who placed the first order using Window Functions.
SELECT c.CustomerID, c.CustomerName, o.OrderDate,
       RANK() OVER (ORDER BY o.OrderDate ASC) AS OrderRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName, o.OrderDate
ORDER BY o.OrderDate ASC
LIMIT 1;

---write a SQL query to find the customer who placed the latest order using Window Functions.
SELECT c.CustomerID, c.CustomerName, o.OrderDate,
       RANK() OVER (ORDER BY o.OrderDate DESC) AS OrderRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName, o.OrderDate
ORDER BY o.OrderDate DESC
LIMIT 1;

--write a SQL query to find customers whose total spending is above the average spending of all customers using Window Functions.
WITH CustomerSpending AS (
    SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent
    FROM Customers c
    JOIN OrderDetails o ON c.CustomerID = o.CustomerID
    GROUP BY c.CustomerID, c.CustomerName
)
SELECT CustomerID, CustomerName, TotalAmountSpent
FROM CustomerSpending
WHERE TotalAmountSpent > (SELECT AVG(TotalAmountSpent) FROM CustomerSpending)
ORDER BY TotalAmountSpent DESC;

---write a SQL query to find the customer who has placed the maximum number of orders using Window Functions.
SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders,
       RANK() OVER (ORDER BY COUNT(o.OrderID) DESC) AS OrderRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
ORDER BY TotalOrders DESC
LIMIT 1;

---write a SQL query to find the customer who has spent the maximum amount using Window Functions.
SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent,
       RANK() OVER (ORDER BY SUM(o.Quantity * o.UnitPrice) DESC) AS SpendingRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
ORDER BY TotalAmountSpent DESC
LIMIT 1;

---write a SQL query to find the name and ID of customers who purchased more than 2 laptops and the total amount spent on laptops using Window Functions.
SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity) AS TotalLaptopsPurchased,
       SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent,
       RANK() OVER (ORDER BY SUM(o.Quantity * o.UnitPrice) DESC) AS SpendingRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
WHERE o.ProductName = 'Laptop'
GROUP BY c.CustomerID, c.CustomerName
HAVING SUM(o.Quantity) > 2
ORDER BY TotalAmountSpent DESC;

---write a SQL query to find the name and ID of customers who placed order more than one and the total amount spent on each order, ordered by the total amount spent in descending order using Window Functions.
SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders,
       SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent,
       RANK() OVER (ORDER BY SUM(o.Quantity * o.UnitPrice) DESC) AS SpendingRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
HAVING COUNT(o.OrderID) > 1
ORDER BY TotalAmountSpent DESC;

---write a SQL query to find the name and ID of customers who placed only one order and the total amount spent on that order using Window Functions.
SELECT c.CustomerID, c.CustomerName, COUNT(o.OrderID) AS TotalOrders,
       SUM(o.Quantity * o.UnitPrice) AS TotalAmountSpent,
       RANK() OVER (ORDER BY SUM(o.Quantity * o.UnitPrice) DESC) AS SpendingRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
HAVING COUNT(o.OrderID) = 1
ORDER BY TotalAmountSpent DESC;

--write a SQL query to find the name and ID of customers who placed orders on the same date and what is the product name and quantity purchased on that date using Window Functions.
SELECT c.CustomerID, c.CustomerName, o.ProductName, o.Quantity, o.OrderDate,
       RANK() OVER (PARTITION BY o.OrderDate ORDER BY c.CustomerID) AS CustomerRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
ORDER BY o.OrderDate, c.CustomerID
;

---write a SQL query to find the top 3 customers based on total amount spent using Window Functions.
SELECT c.CustomerID, c.CustomerName, SUM(o.Quantity * o.UnitPrice) AS Total AmountSpent,
       RANK() OVER (ORDER BY SUM(o.Quantity * o.UnitPrice) DESC) AS SpendingRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CustomerName
ORDER BY TotalAmountSpent DESC
LIMIT 3;

---write a SQL query to find the customer who placed the first order using Window Functions.
SELECT c.CustomerID, c.CustomerName, o.OrderDate,
       RANK() OVER (ORDER BY o.OrderDate ASC) AS OrderRank
FROM Customers c
JOIN OrderDetails o ON c.CustomerID = o.CustomerID
ORDER BY o.OrderDate ASC
LIMIT 1;

-----------------------------------------------------------------------------------------------------------------------------------------
