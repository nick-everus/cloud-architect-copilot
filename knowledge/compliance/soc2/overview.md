# SOC 2 Compliance Overview

## Trust Service Criteria

SOC 2 is based on five Trust Service Criteria (TSC):

### 1. Security (Common Criteria)
Required for all SOC 2 reports. Covers:
- Logical and physical access controls
- System operations
- Change management
- Risk mitigation

### AWS Controls for Security
- IAM with MFA for all users
- CloudTrail for API audit logging
- AWS Config for configuration compliance
- GuardDuty for threat detection
- VPC with Security Groups and NACLs
- KMS for encryption key management

### 2. Availability
System is available for operation as committed.

### AWS Controls for Availability
- Multi-AZ deployments for all critical services
- Auto Scaling for compute
- CloudWatch alarms and automated recovery
- Regular backups with tested restore procedures

### 3. Processing Integrity
System processing is complete, valid, accurate, timely.

### 4. Confidentiality
Information designated as confidential is protected.

### 5. Privacy
Personal information is collected, used, retained, disclosed per privacy notice.

## Key AWS Services for SOC 2

| Control Area | AWS Service |
|---|---|
| Access Control | IAM, AWS SSO, MFA |
| Audit Logging | CloudTrail, CloudWatch Logs |
| Encryption at Rest | KMS, S3 SSE, RDS encryption |
| Encryption in Transit | ACM, TLS endpoints |
| Vulnerability Management | Inspector, ECR scanning |
| Incident Response | GuardDuty, Security Hub |
| Change Management | CodePipeline, CloudFormation |
