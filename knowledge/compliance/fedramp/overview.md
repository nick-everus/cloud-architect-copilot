# FedRAMP Compliance Overview

## What is FedRAMP?

The Federal Risk and Authorization Management Program (FedRAMP) provides a
standardized approach to security assessment, authorization, and continuous
monitoring for cloud products and services used by the US federal government.

## Authorization Levels

- **FedRAMP Low**: Non-sensitive unclassified information
- **FedRAMP Moderate**: Controlled Unclassified Information (CUI); most common
- **FedRAMP High**: Highest impact — law enforcement, financial, health data

## AWS GovCloud

AWS GovCloud (US) regions are designed to meet FedRAMP High requirements.
All FedRAMP workloads should be deployed in AWS GovCloud.

## Key Controls (NIST SP 800-53)

- **AC** (Access Control): Least privilege, separation of duties, MFA
- **AU** (Audit and Accountability): Comprehensive logging, log integrity
- **CM** (Configuration Management): Baseline configurations, change control
- **IA** (Identification and Authentication): Strong authentication, PKI
- **IR** (Incident Response): Documented procedures, testing, reporting to US-CERT
- **SC** (System and Communications Protection): Boundary protection, encryption
- **SI** (System and Information Integrity): Malware protection, security alerts

## Architecture Requirements

- Deploy in AWS GovCloud (us-gov-west-1 or us-gov-east-1)
- FIPS 140-2 validated encryption modules
- Continuous monitoring with weekly vulnerability scans
- Annual penetration testing
- Plan of Action and Milestones (POA&M) tracking
