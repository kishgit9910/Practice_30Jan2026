from AWSConnections import access_key, secret_access_key
import boto3
import os
client = boto3.client('s3',aws_access_key_id=access_key, aws_secret_access_key= secret_access_key)

for file in os.listdir():
    if '.parquet' in file: 
        print("file name" , file)
        upload_file_bucket = 'jegan-demo' 
        upload_file_key = 'sg_parq/' + str(file) 
        print(upload_file_key)
        client.upload_file(file,upload_file_bucket, upload_file_key)
