AWS Cloud Deception & Autonomous Incident Response (S3 Honey-Token SOAR)


📌 Project Overview & Real-World Problem

Traditional cloud firewalls and IAM policies cannot immediately detect when an attacker uses valid, stolen IAM credentials to silently exfiltrate data. To solve this real-world cloud security challenge, I built an Active Cloud Deception & Automated Containment (SOAR) pipeline on AWS.

🏗️ Architecture & Workflow

Show Code
Download diagram SVG
1. Cloud Deception (Honey-Token): Deployed a realistic decoy S3 bucket (confidential-finance-vault) containing a fake credential dump (aws_root_backup_keys.csv).
2. Object-Level Telemetry: Configured AWS CloudTrail S3 Data Events to capture GetObject, PutObject, and DeleteObject API calls on the decoy vault.
3. Real-Time Event Routing: Built an Amazon EventBridge rule matching access events to the honey-token bucket.
4. Autonomous Containment (SOAR): Triggered an AWS Lambda (Python Boto3) function that attaches an inline DenyAll quarantine policy to the compromised IAM user within seconds and dispatches a high-priority forensic alert via Amazon SNS.

🛠️ AWS Services & Technologies

• Cloud Security & Detection: AWS CloudTrail (Data Events), Amazon EventBridge, AWS IAM
• Storage & Deception: Amazon S3
• Serverless Automation & Alerting: AWS Lambda (Python 3.12 / Boto3), Amazon SNS

📂 Repository Structure

• lambda_function.py – Python Boto3 SOAR containment and SNS alerting code
• eventbridge-rule.json – EventBridge detection rule pattern for S3 honey-token access
• screenshots/ – Live execution proof (EventBridge rule, IAM DenyAll quarantine attachment, and SNS email alert)
