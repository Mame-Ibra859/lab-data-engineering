-- Show the sales numbers for each movie that did better internationally rather than domestically ✓

SELECT * FROM movies 
INNER JOIN boxoffice 
on movies.id=boxoffice.movie_id 
where international_sales > domestic_sales;