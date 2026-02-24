import mysql.connector # type: ignore

def connect_to_db():
    return mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "6EggsOmelette",
    database = "dummy_project"
)


def get_basic_info(cursor):
    queries = {
        # 1
        "Total Suppliers": "select count(*) as Total_Suppliers from suppliers;",
        #2
        "Total Products": "select count(*) as Total_Products from products;",
        # 3
        "Total Categories Dealing": "select count(distinct category) as Total_Categories from products;",
        # 4
        "Total Sales(Last 3 Months)":
            """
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
            """,
        # 5
        "Total Restock value(Last 3 Months)":
            """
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
            """,
        # 6
        "Below Reorder & No Pending Reorders":
            """
            select count(*) from products as p where p.stock_quantity < p.reorder_level
                and product_id NOT IN
                (
                    select distinct product_id from reorders where status = "Pending"
                )
            """   
    }
    # for loop to execute and fetch the result
    result = {}
    for label, query in queries.items():
        cursor.execute(query)
        row = cursor.fetchone()
        result[label] = list(row.values())[0]
    
    return result



def get_additional_tables(cursor):
    queries = {
    # 1
    "Supplier Contact Details": "select supplier_name, contact_name, email, phone from suppliers;",
    # 2
    "Products with Suppliers and Stock": 
    """select p.product_name, s.supplier_name, p.stock_quantity, p.reorder_level
    from products as p
    Join suppliers s
    on p.supplier_id = s.supplier_id
    order by p.product_name asc;""",
    #3
    "Products Needing Reorder": "select product_id, product_name, stock_quantity, reorder_level from products where stock_quantity < reorder_level;"
    }
    tables = {}
    for label, query in queries.items():
        cursor.execute(query)
        tables[label] = cursor.fetchall()
    
    return tables