# AWS High Availability Patterns

## Multi-AZ Architecture

Deploy all stateful resources (RDS, ElastiCache) with Multi-AZ enabled.
Distribute stateless compute (EC2, ECS, Lambda) across 3 or more AZs using
an Application Load Balancer.

## Key Services

- **Route 53**: DNS with health checks and failover routing policies
- **CloudFront**: Global CDN with edge locations for low-latency delivery
- **ALB/NLB**: Distributes traffic across healthy targets across AZs
- **ECS Fargate**: Serverless container hosting; tasks spread across AZs automatically
- **EC2 Auto Scaling**: Maintains desired capacity and replaces unhealthy instances
- **RDS Multi-AZ**: Synchronous replication with automatic failover (< 2 minutes)
- **ElastiCache**: In-memory cache for reducing database load

## Reference Architecture: 3-Tier Web Application

```
Internet → CloudFront → WAF → ALB (public subnets, 3 AZs)
                                ↓
                    ECS Fargate (private subnets, 3 AZs)
                                ↓
              ElastiCache Redis | RDS PostgreSQL Multi-AZ
```

## RTO / RPO Targets

- Single-region Multi-AZ: RTO < 2 minutes, RPO ~ 0
- Multi-region active-passive: RTO ~ 5-30 minutes, RPO < 1 minute
- Multi-region active-active: RTO ~ seconds, RPO ~ 0

## Cost Considerations

Multi-AZ typically doubles data-tier costs. Evaluate against SLA requirements.
