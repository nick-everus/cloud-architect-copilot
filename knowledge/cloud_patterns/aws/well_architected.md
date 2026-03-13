# AWS Well-Architected Framework

## Overview

The AWS Well-Architected Framework provides guidance for building secure, high-performing, resilient, and efficient infrastructure for cloud applications.

## Five Pillars

### 1. Operational Excellence
- Perform operations as code
- Make frequent, small, reversible changes
- Refine operations procedures frequently
- Anticipate failure
- Learn from all operational events and failures

### 2. Security
- Implement a strong identity foundation using IAM with least-privilege access
- Enable traceability with CloudTrail, Config, and GuardDuty
- Apply security at all layers (VPC, subnets, endpoints, load balancers, instances, OS, application)
- Automate security best practices
- Protect data in transit and at rest using KMS and ACM
- Keep people away from data — use automation over manual access

### 3. Reliability
- Automatically recover from failure using Auto Scaling and multi-AZ deployments
- Test recovery procedures regularly (GameDays, chaos engineering)
- Scale horizontally to increase aggregate system availability
- Stop guessing capacity — use Auto Scaling
- Manage change through automation (Infrastructure as Code)

### 4. Performance Efficiency
- Use serverless architectures where appropriate (Lambda, Fargate)
- Go global in minutes using CloudFront and Route 53
- Use advanced technologies via managed services (RDS, ElastiCache, OpenSearch)
- Experiment more often with disposable resources
- Consider mechanical sympathy — understand how cloud services work

### 5. Cost Optimization
- Implement cloud financial management
- Adopt a consumption model — pay for what you use
- Measure overall efficiency with CloudWatch metrics
- Stop spending money on undifferentiated heavy lifting
- Analyze and attribute expenditure using Cost Explorer and tagging

## Common Architecture Patterns

### Multi-AZ High Availability
Deploy workloads across at least two Availability Zones with automatic failover.

### Auto Scaling
Use EC2 Auto Scaling Groups or ECS Service Auto Scaling to match capacity to demand.

### Managed Database Services
Use RDS Multi-AZ for relational databases. Use ElastiCache for in-memory caching.

### Content Delivery
Use CloudFront for global content delivery and DDoS protection with AWS Shield.

### VPC Design
Separate public and private subnets. Place application and database tiers in private subnets.
Use NAT Gateways for outbound internet access from private subnets.
