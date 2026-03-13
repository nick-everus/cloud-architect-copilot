# HIPAA Compliance Overview

## Applicability

HIPAA applies to covered entities (healthcare providers, health plans) and
their business associates who handle Protected Health Information (PHI).

## Key Requirements

### Administrative Safeguards
- Assigned security responsibility
- Workforce training and management
- Access management procedures
- Incident response procedures
- Contingency plan (backup, DR)

### Physical Safeguards
- Facility access controls
- Workstation use policies
- Device and media controls

### Technical Safeguards
- Access control (unique user IDs, automatic logoff, encryption)
- Audit controls (hardware, software, activity logs)
- Integrity controls (authentication mechanisms)
- Transmission security (encryption in transit)

## AWS HIPAA-Eligible Services

AWS offers a HIPAA Business Associate Addendum (BAA). HIPAA-eligible services include:
- Amazon EC2, ECS, EKS, Lambda
- Amazon RDS, DynamoDB, Aurora
- Amazon S3 (with encryption)
- Amazon CloudWatch, CloudTrail
- AWS KMS
- Amazon VPC

## Architecture Requirements for HIPAA

- Encrypt all PHI at rest (KMS with CMKs)
- Encrypt all PHI in transit (TLS 1.2+)
- Enable CloudTrail in all regions
- Implement strict IAM with MFA
- Enable VPC Flow Logs
- Regular penetration testing
- Automated vulnerability scanning
- Business Associate Agreement with AWS
