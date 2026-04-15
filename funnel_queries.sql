CREATE DATABASE ecommerce_project;
USE ecommerce_project;
SELECT COUNT(*) AS total_rows
FROM events;
#FUNNEL QUERY
SELECT event_type,
       COUNT(*) AS total_events,
       COUNT(DISTINCT user_id) AS
users
FROM events
GROUP BY event_type;
#REVENUE
SELECT SUM(price) AS total_revenue,
       AVG(price) AS avg_order_value
FROM events
WHERE event_type = 'purchase';       
#TOP BRANDS
SELECT brand,
       SUM(price) AS revenue
FROM events
WHERE event_type = 'purchase'
GROUP BY brand
ORDER BY revenue DESC
LIMIT 10;
#DAILY TREND
SELECT DATE(event_time) AS order_date,
       SUM(price) AS revenue
FROM events
WHERE event_type = 'purchase'
GROUP BY DATE(event_time)
ORDER BY order_date;       
#CATEGORY REVENUE
SELECT category_code,
      SUM(price) AS revenue
FROM events
WHERE event_type = 'purchase'
GROUP BY category_code
ORDER BY revenue DESC;      
#TOP USERS
SELECT user_id,
       COUNT(*) AS orders,
       SUM(price) AS total_spent
FROM events
WHERE event_type = 'purchase'
GROUP BY user_id
ORDER BY total_spent DESC
LIMIT 10;

       


