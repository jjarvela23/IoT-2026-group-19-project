import psycopg2
import boto3

import datetime

class Sample:
    def __init__(self, timestamp, temperature, humidity, pressure):
        self.timestamp = timestamp
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure

class Credentials:
    def __init__(self, host, port, database, username, password):
        self.host = host
        self.port = port
        self.database = database
        self.username = username
        self.password = password

def executeCommand(credentials: Credentials, cmd: str):
    conn = psycopg2.connect(
        host = credentials.host,
        port = credentials.port,
        database = credentials.database,
        user = credentials.database,
        password = credentials.password,
        sslmode = 'verify-full',
        sslrootcert = './global-bundle.pem'
    )
    cur = conn.cursor()
    cur.execute(cmd)
    conn.commit()

    cur.close()
    conn.close()

def queryCommand(credentials: Credentials, query: str):
    conn = psycopg2.connect(
        host = credentials.host,
        port = credentials.port,
        database = credentials.database,
        user = credentials.database,
        password = credentials.password,
        sslmode = 'verify-full',
        sslrootcert = './global-bundle.pem'
    )
    cur = conn.cursor()
    cur.execute(query)
    result = cur.fetchall()

    cur.close()
    conn.close()
    return result

def getSamplesFromQuery(queryResult):
    samples = []
    for result in queryResult:
        samples.append(Sample(result[0], result[1], result[2], result[3]))

    return samples

def convertTimestamp(timestamp: float) -> str:
    """Convert a Python timestamp to the correct SQL format"""
    return datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

def addSample(credentials: Credentials, sample: Sample) -> None:
    """Add a single sample to the database"""
    cmd = f"INSERT INTO Weather VALUES ('{sample.timestamp}', {sample.temperature}, {sample.humidity}, {sample.pressure});"
    executeCommand(credentials, cmd)

def getSamplesBetween(credentials: Credentials, startTime: str, endTime: str) -> List[Sample]:
    """Get a series of samples between startTime and endTime"""
    cmd = f"SELECT * FROM Weather WHERE Timestamp BETWEEN '{startTime}' AND '{endTime}';"
    return getSamplesFromQuery(queryCommand(credentials, cmd))

def getLatestSamples(credentials: Credentials, n: int) -> List[Sample]:
    """Get the n latest samples"""
    cmd = f"SELECT * FROM Weather ORDER BY Timestamp DESC LIMIT {n};"
    return getSamplesFromQuery(queryCommand(credentials, cmd))
