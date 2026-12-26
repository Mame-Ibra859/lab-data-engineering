SELECT 'doublons_order_id' AS test, COUNT(*) AS violations FROM (
  SELECT order_id FROM northwind_raw.orders_staging GROUP BY order_id HAVING COUNT(*) > 1)
UNION ALL
SELECT 'expedie_avant_commande', COUNT(*) FROM northwind_raw.orders_staging WHERE shipped_date < 
order_date
UNION ALL
SELECT 'freight_negatif', COUNT(*) FROM northwind_raw.orders_staging WHERE freight < 0
UNION ALL
SELECT 'order_date_manquante', COUNT(*) FROM northwind_raw.orders_staging WHERE order_date IS NULL;