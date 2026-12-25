
DROP SCHEMA IF EXISTS dwh CASCADE;
CREATE SCHEMA Dwh;
CREATE TABLE Dwh.dim_product (
    product_key SERIAL PRIMARY KEY,
    product_id INT,
    product_name VARCHAR(255),
    category_name VARCHAR(255),
    discontinued BOOLEAN
);

CREATE TABLE Dwh.dim_customer (
   customer_key SERIAL PRIMARY KEY,
   customer_id VARCHAR(5),
   company_name VARCHAR(255),
   city VARCHAR(255),
   region VARCHAR(255),
   country VARCHAR(255),
   valid_from DATE NOT NULL,
   valid_to DATE NOT NULL DEFAULT '9999-12-31',
   is_current BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE Dwh.dim_employee (
   employee_key SERIAL PRIMARY KEY,
   employee_id INT,
   full_name VARCHAR(255),
   title VARCHAR(255)
);

CREATE TABLE Dwh.dim_date (
   date_key INT PRIMARY KEY,
   full_date DATE,
   year INT,
   quarter INT,
   month INT,
   month_name VARCHAR(255),
   day INT,
   iso_dow INT,
   day_name VARCHAR(255),
   is_weekend BOOLEAN
);


CREATE TABLE Dwh.fact_sales (
   order_id INT NOT NULL,
   date_key INT NOT NULL,
   customer_key INT NOT NULL,
   product_key INT NOT NULL,
   employee_key INT NOT NULL,
   unit_price DECIMAL(10, 2),
   quantity INT,
   discount DECIMAL(10, 2),
   sales_amount DECIMAL(10, 2),
   PRIMARY KEY (order_id, product_key),
   CONSTRAINT fk_date FOREIGN KEY (date_key) REFERENCES Dwh.dim_date(date_key),
   CONSTRAINT fk_customer FOREIGN KEY (customer_key) REFERENCES Dwh.dim_customer(customer_key),
   CONSTRAINT fk_product FOREIGN KEY (product_key) REFERENCES Dwh.dim_product(product_key),
   CONSTRAINT fk_employee FOREIGN KEY (employee_key) REFERENCES Dwh.dim_employee(employee_key)
);
