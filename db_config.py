import mysql.connector

def get_database_connection():

 connection=mysql.connector.connect(
host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
user="33fB3uaLvK8yusR.root",
password="mOOs8R7OWLv4vUnp", 
database="student_task",
port=4000

)
 return connection