use dummy_project;
select * from products;
select * from reorders; 
select * from shipments;
select * from stock_entries;
select * from suppliers;
# Basic Metrics
-- 1 Total suppliers
select count(*) as Total_Suppliers from suppliers;

-- 2 Total Products
select count(*) as Total_Products from products;

-- 3 Total Categories
select count(distinct category) as Total_Categories from products;

-- 4 Total sales made in last 3 months
select round(sum(abs(se.change_quantity)*p.price),2) as total_sales_value_in_last_3_months
from
stock_entries as se
join products p
on
se.product_id = p.product_id
where se.change_type = "Sale"
and
se.entry_date >=
(
	select date_sub(max(se.entry_date), interval 3 month) from stock_entries
);


-- 5 Total restock value in last 3 months
select round(sum(abs(se.change_quantity)*p.price),2) as total_restock_value_in_last_3_months
from
stock_entries as se
join products p
on se.product_id = p.product_id
where se.change_type = "Restock"
and
se.entry_date >=
(
	select date_sub(max(se.entry_date), interval 3 month) from stock_entries
);

-- 6 Products below reorder level and ther's no pending reorder request
select count(*) from products as p where p.stock_quantity < p.reorder_level
and product_id NOT IN
(select distinct product_id from reorders where status = "Pending");

# Additional Information

-- 7 Suppliers and their contact details
select supplier_name, contact_name, email, phone from suppliers;

-- 8 Product with their suppliers and current stock
select p.product_name, s.supplier_name, p.stock_quantity, p.reorder_level
from products as p
Join suppliers s
on p.supplier_id = s.supplier_id
order by p.product_name asc;

-- 9 Products needing reorder
select product_id, product_name, stock_quantity, reorder_level from products where stock_quantity < reorder_level;


