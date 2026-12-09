
from database import fetch_data, execute_query


# READ
def get_customers():

    query = """
        SELECT CustomerID,
               FName AS FirstName,
               LName AS LastName,
               Email,
               Phone
        FROM CUSTOMERS
        ORDER BY LName, FName
    """

    return fetch_data(query)


# CREATE
def add_customer(first_name, last_name, email, phone):

    query = """
        INSERT INTO CUSTOMERS
            (FName, LName, Email, Phone)
        VALUES (%s, %s, %s, %s)
    """

    return execute_query(
        query,
        (first_name, last_name, email, phone)
    )


# UPDATE
def update_customer(customer_id, first_name,
                    last_name, email, phone):

    query = """
        UPDATE CUSTOMERS
        SET FName = %s,
            LName = %s,
            Email = %s,
            Phone = %s
        WHERE CustomerID = %s
    """

    return execute_query(
        query,
        (first_name, last_name, email,
         phone, customer_id)
    )


# DELETE
def delete_customer(customer_id):

    query = """
        DELETE FROM CUSTOMERS
        WHERE CustomerID = %s
    """

    return execute_query(query, (customer_id,))
