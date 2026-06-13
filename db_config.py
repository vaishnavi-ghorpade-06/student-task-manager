import mysql.connector


def get_database_connection():
    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="32uvHotKctDjM65.root",
        password="D0tBCqf8S1x4NLTa",
        database="student_task_manager",
        port=4000
    )
    return connection
