import psycopg2
import boto3

import datetime

class Sample:
    def __init__(self, device_id, temperature, humidity, pressure, timestamp):
        self.device_id = device_id
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.timestamp = timestamp

class Credentials:
    def __init__(self, host, port, database, username, password):
        self.host = host
        self.port = port
        self.database = database
        self.username = username
        self.password = password

def executeCommand(conn: psycopg2.connection, cmd: str):
    cur = conn.cursor()
    cur.execute(cmd)
    conn.commit()

    cur.close()
    conn.close()

def queryCommand(conn: psycopg2.connection, query: str):
    cur = conn.cursor()
    cur.execute(query)
    result = cur.fetchall()

    cur.close()
    conn.close()
    return result

def getSamplesFromQuery(queryResult):
    print(queryResult)
    samples = []
    for result in queryResult:
        samples.append(Sample(result[1], result[2], result[3], result[4], result[5]))

    return samples

def openConnection(credentials: Credentials) -> psycopg2.connection:
    """Open a connection to the PostgreSQL database. Returns a psycopg2.connection that must be closed when finished operating on the database."""
    conn = psycopg2.connect(
        host = credentials.host,
        port = credentials.port,
        database = credentials.database,
        user = credentials.username,
        password = credentials.password,
        sslmode = 'require'
    )
    return conn

def convertTimestamp(timestamp: float) -> str:
    """Convert a Python timestamp to the correct SQL format"""
    return datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

def addSample(conn: psycopg2.connection, sample: Sample) -> None:
    """Add a single sample to the database"""
    cmd = (
        f"INSERT INTO Weather (device_id, temperature, humidity, pressure, timestamp) "
        f"VALUES ('{sample.device_id}', '{sample.temperature}', '{sample.humidity}', '{sample.pressure}', '{sample.timestamp}');"
    )
    executeCommand(conn, cmd)

def getSamplesBetween(conn: psycopg2.connection, startTime: str, endTime: str) -> list[Sample]:
    """Get a series of samples between startTime and endTime"""
    cmd = f"SELECT * FROM Weather WHERE Timestamp BETWEEN '{startTime}' AND '{endTime}';"
    return getSamplesFromQuery(queryCommand(conn, cmd))

def getLatestSamples(conn: psycopg2.connection, n: int) -> list[Sample]:
    """Get the n latest samples"""
    cmd = f"SELECT * FROM Weather ORDER BY Timestamp DESC LIMIT {n};"
    return getSamplesFromQuery(queryCommand(conn, cmd))

def createTable(conn: psycopg2.connection):
    cmd = f"CREATE TABLE IF NOT EXISTS Weather (id SERIAL PRIMARY KEY, device_id VARCHAR(255) , temperature VARCHAR(255) NOT NULL, humidity VARCHAR(255) NOT NULL, pressure VARCHAR(255) NOT NULL, timestamp VARCHAR(255) NOT NULL)"
    executeCommand(conn, cmd)
