from db_connect import get_engine
from sqlalchemy import text

def run_transformation():
    engine = get_engine()

    with engine.connect() as conn:

        print("=" * 50)
        print("STARTING TRANSFORMATION")
        print("=" * 50)

        # --------------------------------
        # STEP 1: Load dim_customer
        # --------------------------------
        print("Building warehouse.dim_customer...")

        conn.execute(text("""
            DELETE FROM warehouse.dim_customer;

            INSERT INTO warehouse.dim_customer (
                customer_id,
                name,
                city,
                state,
                country
            )
            SELECT DISTINCT
                customer_id,
                name,
                city,
                state,
                country
            FROM staging.customers;
        """))

        print("  ✅ dim_customer loaded")

        # --------------------------------
        # STEP 2: Load dim_product
        # --------------------------------
        print("Building warehouse.dim_product...")

        conn.execute(text("""
            DELETE FROM warehouse.dim_product;

            INSERT INTO warehouse.dim_product (
                product_id,
                product_name,
                category,
                sub_category,
                price,
                brand
            )
            SELECT DISTINCT
                product_id,
                product_name,
                category,
                sub_category,
                price,
                brand
            FROM staging.products;
        """))

        print("  ✅ dim_product loaded")

        # --------------------------------
        # STEP 3: Load dim_date
        # --------------------------------
        print("Building warehouse.dim_date...")

        conn.execute(text("""
            DELETE FROM warehouse.dim_date;

            INSERT INTO warehouse.dim_date (
                date_id,
                day,
                month,
                year,
                quarter,
                month_name,
                day_of_week
            )
            SELECT DISTINCT
                order_date::DATE                              AS date_id,
                EXTRACT(DAY     FROM order_date::DATE)::INT  AS day,
                EXTRACT(MONTH   FROM order_date::DATE)::INT  AS month,
                EXTRACT(YEAR    FROM order_date::DATE)::INT  AS year,
                EXTRACT(QUARTER FROM order_date::DATE)::INT  AS quarter,
                TO_CHAR(order_date::DATE, 'Month')           AS month_name,
                TO_CHAR(order_date::DATE, 'Day')             AS day_of_week
            FROM staging.orders;
        """))

        print("  ✅ dim_date loaded")

        # --------------------------------
        # STEP 4: Load fact_sales
        # --------------------------------
        print("Building warehouse.fact_sales...")

        conn.execute(text("""
            DELETE FROM warehouse.fact_sales;

            INSERT INTO warehouse.fact_sales (
                order_id,
                customer_id,
                product_id,
                date_id,
                quantity,
                unit_price,
                discount_percent,
                revenue
            )
            SELECT
                o.order_id,
                o.customer_id,
                oi.product_id,
                o.order_date::DATE                                AS date_id,
                oi.quantity,
                oi.unit_price,
                oi.discount_percent,
                ROUND(
                    oi.quantity
                    * oi.unit_price
                    * (1 - oi.discount_percent / 100.0)
                , 2)                                              AS revenue
            FROM staging.orders o
            JOIN staging.order_items oi
                ON o.order_id = oi.order_id;
        """))

        print("  ✅ fact_sales loaded")

        conn.commit()

        print("=" * 50)
        print("TRANSFORMATION COMPLETE!")
        print("=" * 50)

if __name__ == "__main__":
    run_transformation()