import json
import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
table = dynamodb.Table('CloudGuardEvents')
sqs = boto3.client('sqs', region_name='ap-south-1')
QUEUE_URL = 'https://sqs.ap-south-1.amazonaws.com/851382689303/cloudguard-threat-queue'

def lambda_handler(event, context):
    event_id = str(uuid.uuid4())
    threat_level = 'HIGH'
    
    # Save to DynamoDB
    table.put_item(Item={
        'eventId': event_id,
        'timestamp': datetime.now().isoformat(),
        'message': 'Security scan completed',
        'threatLevel': threat_level,
        'status': 'detected',
        'builder': 'G. Dharan'
    })
    
    # If HIGH threat → send to SQS queue
    if threat_level == 'HIGH':
        sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps({
                'eventId': event_id,
                'threatLevel': threat_level,
                'message': 'High threat detected - needs analysis'
            })
        )
    
    response = table.scan()
    
    return {
        'statusCode': 200,
        'headers': {'Access-Control-Allow-Origin': '*'},
        'body': json.dumps({
            'message': 'CloudGuard API is live!',
            'totalEvents': response['Count'],
            'threatSentToQueue': True
        })
    }
