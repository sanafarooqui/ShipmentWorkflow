import sqlite3
from sqlite3 import Error

from fastapi import FastAPI, HTTPException, status
from scalar_fastapi import get_scalar_api_reference    
from typing import Any

from api.schemas.shipment import ShipmentCreate, ShipmentRead, ShipmentUpdate  

class Database:

    DB_NAME = "shipments.db"

    def __init__(self):
        self.conn = sqlite3.connect(self.DB_NAME, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_tables()
      

    def create_connection(self, db_file):
        """ create a database connection to the SQLite database
            specified by db_file
        :param db_file: database file
        :return: Connection object or None
        """
        self.conn = None
        try:
            self.conn = sqlite3.connect(db_file)
            return self.conn
        except Error as e:
            print(e)

        return self.conn

    def close_connection(self):
        """ close database connection
        :param conn: Connection object
        """
        if self.conn:
            self.conn.close()

    def execute_query(self, query, params=()):
        """ Execute a single query
        :param conn: Connection object
        :param query: a SQL query
        :param params: parameters for the SQL query
        """
        try:
            self.cursor = self.conn.cursor()
            self.cursor.execute(query, params)
            self.conn.commit()
        except Error as e:
            print(e)    

    def fetch_one(self, query, params=()):
        """ Fetch a single row from the database
        :param conn: Connection object
        :param query: a SQL query
        :param params: parameters for the SQL query
        :return: a single row
        """
        try:
            self.cursor.execute(query, params)
            row = self.cursor.fetchone()
            return row
        except Error as e:
            print(e)
            return None

    def create_tables(self):
        """ create tables in the database
        :param conn: Connection object
        """
        create_table_str = """
        CREATE TABLE IF NOT EXISTS shipments (
            shipment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            destination TEXT,
            weight_kg REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending'
        );
        """
        self.execute_query(create_table_str)

    def update_shipment_status(self,id: int, shipment: ShipmentUpdate) -> ShipmentRead | None:
        """ Update shipment status
        :param conn: Connection object
        :param shipment_id: id of the shipment
        :param status: new status of the shipment
        """
        update_query = """
        UPDATE shipments
        SET status = ?
        WHERE shipment_id = ?;
        """
        self.execute_query( update_query, (shipment.status, id))
        return self.get_shipment_by_id(id)

    def delete_shipment(self, shipment_id: int):
        """ Delete a shipment
        :param conn: Connection object
        :param shipment_id: id of the shipment
        """
        delete_query = """
        DELETE FROM shipments
        WHERE shipment_id = ?;
        """
        self.execute_query(delete_query, (shipment_id,))

    def insert_shipment(self, shipment : ShipmentCreate):
        """ Insert a new shipment
        :param conn: Connection object
        :param content: content of the shipment
        :param destination: destination of the shipment
        :param weight_kg: weight of the shipment in kilograms
        :return: id of the inserted shipment
        """
        insert_query = """
        INSERT INTO shipments (content, destination, weight_kg)
        VALUES (?, ?, ?);
        """
       
        self.cursor.execute(insert_query, (shipment.content, shipment.destination, shipment.weight_kg))
        self.conn.commit()
        return self.cursor.lastrowid    

    def get_shipment_by_id(self, shipment_id) -> ShipmentRead | None:
        """ Get a shipment by id
        :param conn: Connection object
        :param shipment_id: id of the shipment
        :return: shipment row
        """
        select_query = """
        SELECT * FROM shipments
        WHERE shipment_id = ?;
        """

        row = self.fetch_one( select_query, (shipment_id,))
        if row:
            return ShipmentRead(
                shipment_id=row[0],
                content=row[1],
                destination=row[2],
                weight_kg=row[3],
                status=row[4]
            )
        else:   
            return None

        
    

