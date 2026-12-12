# Business Analysis Questions

Questions are evaluated only when the required fields are present and valid.

## Sales and Order Analysis
1. How many orders are present?
2. What is the total and average order value?
3. What is the median order value?
4. How are order values distributed?
5. Which order value ranges contain the most orders?
6. How many unique customer IDs are present?

## Platform Analysis
7. Which platform has the most orders?
8. Which platform has the highest average order value?
9. Which platform has the highest total order value?
10. Which platform has the shortest average delivery time?
11. Which platform has the highest average service rating?
12. How do delay and refund-request counts compare by platform?

## Delivery Performance Analysis
13. What is the average, median, minimum, and maximum delivery time?
14. What percentage of orders are marked delayed?
15. What percentage are marked not delayed among records with a known delay flag?
16. How is delivery time distributed?
17. How do delay flags vary by platform?
18. Are delay-flagged orders rated differently from non-delayed orders?

## Product Category Analysis
19. Which category has the most orders?
20. Which category has the highest total order value?
21. What is the average order value by category?
22. How does delivery time vary by category?
23. How do ratings vary by category?
24. How many refund requests are associated with each category?

## Customer Satisfaction Analysis
25. What is the average service rating?
26. What share of valid ratings are 4 or 5?
27. What is the distribution of service ratings?
28. How do ratings compare across platforms?
29. How do ratings compare between delay-flagged and non-delayed records?

## Customer Feedback Analysis
30. Which feedback text occurs most frequently?
31. How frequently do feedback entries mention delivery speed or reliability?
32. How frequently do entries report missing or wrong items?
33. What is the feedback distribution by platform?
34. Which feedback entries co-occur most often with low ratings?

## Refund Analysis
35. How many records have a refund request?
36. What share of records with a known refund flag are marked Yes?
37. How do refund counts and rates vary by platform?
38. How do refund counts and rates vary by category?
39. How do refund-request rates compare for delayed versus non-delayed orders?
40. Which feedback labels occur most frequently among refund-request records?

## Service Rating Analysis
41. How many records have each rating?
42. Which platform has the highest average rating?
43. How do product categories compare on average rating?
44. How do customer feedback values map to ratings?
45. What share of valid ratings are below 3?

## Date/time analysis limitation
Calendar trends (such as month-over-month demand, weekday patterns, and time-of-day performance) are intentionally excluded unless valid full timestamps are available. The uploaded file has time-like fragments without a calendar date.
