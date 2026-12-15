import json
import boto3
iam = boto3.client('iam')
sns = boto3.client('sns')
SNS_TOPIC_ARN = "arn:aws:sns:ap-south-1:111867605342:HoneyToken-Breach-Alerts"
def lambda_handler(event, context):
detail = event.get('detail', {})
user_identity = detail.get('userIdentity', {})
user_name = user_identity.get('userName', 'Unknown')
source_ip = detail.get('sourceIPAddress', 'Unknown')
event_name = detail.get('eventName', 'Unknown')
bucket_name = detail.get('requestParameters', {}).get('bucketName', 'Unknown')

Protect primary admin accounts from accidental lockout

if user_name in ['jagancloud', 'Unknown']:
return {'statusCode': 200, 'body': 'Ignored admin/root activity'}

1. Autonomous Containment: Attach inline DenyAll quarantine policy

deny_policy = {
"Version": "2012-10-17",
"Statement": [{"Effect": "Deny", "Action": "", "Resource": ""}]
}
iam.put_user_policy(
UserName=user_name,
PolicyName='Emergency-HoneyToken-Quarantine-DenyAll',
PolicyDocument=json.dumps(deny_policy)
)

2. Alerting: Dispatch high-priority SOC alert via Amazon SNS

alert_msg = (
f"CRITICAL CLOUD DECEPTION ALERT: HONEY-TOKEN TRIGGERED!\n\n"
f"• Compromised IAM User: {user_name}\n"
f"• Action Performed: {event_name}\n"
f"• Decoy Bucket Accessed: {bucket_name}\n"
f"• Attacker Source IP: {source_ip}\n\n"
f"AUTOMATED CONTAINMENT EXECUTED:\n"
f"Attached 'Emergency-HoneyToken-Quarantine-DenyAll' policy. User is now completely locked out."
)
sns.publish(
TopicArn=SNS_TOPIC_ARN,
Subject="[SOAR ALERT] AWS Honey-Token Accessed - User Quarantined!",
Message=alert_msg
)
return {'statusCode': 200, 'body': f'Quarantined user {user_name}'}
