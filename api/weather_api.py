import psycopg2
import boto3

import datetime

class Sample:
    def __init__(self, timestamp, temperature, humidity, pressure):
        self.timestamp = datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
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

def executeCommand(credentials: Credentials, cmd: str) -> None:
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

def addSample(credentials: Credentials, sample: Sample) -> None:
    cmd = f"INSERT INTO Weather VALUES ('{sample.timestamp}', {sample.temperature}, {sample.humidity}, {sample.pressure});"
    executeCommand(credentials, cmd)

def getSamples(credentials: Credentials, startTime: int, endTime: int) -> List[Sample]:
    ... # TODO
