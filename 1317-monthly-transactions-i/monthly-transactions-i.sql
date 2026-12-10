# Write your MySQL query statement below
select
    left(trans_date, 7) AS month,
    country, 
    count(id) AS trans_count,
    sum(state = 'approved') AS approved_count,
    sum(amount) AS trans_total_amount,
    sum((state = 'approved') * amount) AS approved_total_amount
from
    Transactions
group by
    month, country;