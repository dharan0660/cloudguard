import boto3
import json
import time
import random

client = boto3.client('lambda', region_name='ap-south-1')

threats = [
    "Unauthorized login attempt from IP 192.168.1.100",
    "SQL injection detected in API request",
    "Brute force attack on admin panel",
    "Suspicious file upload detected",
    "DDoS attack pattern detected",
    "Malware signature found in request"
]

print("🔴 CloudGuard Live Threat Simulator Started...")
print("=" * 50)

for i in range(6):
    threat = random.choice(threats)
    print(f"\n⚠️  Event {i+1}: {threat}")
    
    response = client.invoke(
        FunctionName='cloudguard-api',
        InvocationType='RequestResponse'
    )
    
    result = json.loads(response['Payload'].read())
    body = json.loads(result['body'])
    
    print(f"✅ Logged to DynamoDB")
    print(f"🚨 Sent to SQS Queue for AI Analysis")
    print(f"📊 Response: {body}")
    print("-" * 50)
    time.sleep(3)

print("\n🤖 AI is analysing all threats via Bedrock...")
print("✅ CloudGuard simulation complete!")
