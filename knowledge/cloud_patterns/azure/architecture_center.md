# Azure Architecture Center — Key Patterns

## Azure Well-Architected Framework

Microsoft's guidance mirrors AWS WAF with five pillars:
Reliability, Security, Cost Optimization, Operational Excellence, Performance Efficiency.

## Core High-Availability Services

- **Azure Front Door**: Global load balancing and CDN
- **Application Gateway**: Regional L7 load balancer with WAF
- **Azure Kubernetes Service (AKS)**: Managed Kubernetes
- **Azure App Service**: PaaS for web apps
- **Azure SQL Database**: Managed SQL with geo-redundancy
- **Azure Cosmos DB**: Multi-region NoSQL database
- **Azure Cache for Redis**: In-memory caching
- **Azure Blob Storage**: Object storage

## Availability Zones

Azure regions with AZs support zone-redundant deployments.
Use Availability Zone-aware services (AKS, Azure SQL, Blob with ZRS).

## Reference Architecture: Web Application

```
Users → Azure Front Door → App Gateway (WAF) → AKS Cluster
                                                     ↓
                               Azure Cache for Redis | Azure SQL (Geo-redundant)
```

## Security

- Azure Active Directory for identity
- Azure Key Vault for secrets
- Microsoft Defender for Cloud for posture management
- Network Security Groups for micro-segmentation
