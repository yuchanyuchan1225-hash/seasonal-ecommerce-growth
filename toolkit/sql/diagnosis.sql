-- SQLite: import traffic.csv into a table named traffic with matching columns.
SELECT period,page,channel,device,SUM(sessions) AS sessions,
100.0*SUM(purchase_events)/NULLIF(SUM(sessions),0) AS purchase_events_per_100_sessions,
100.0*SUM(add_to_cart_events)/NULLIF(SUM(sessions),0) AS cart_events_per_100_sessions,
1.0*SUM(revenue)/NULLIF(SUM(sessions),0) AS revenue_per_session
FROM traffic GROUP BY period,page,channel,device;
