# Google Cloud Architecture Framework

## Six Pillars

1. Operational Excellence
2. Security, Privacy, and Compliance
3. Reliability
4. Cost Optimization
5. Performance Optimization
6. Sustainability

## Core High-Availability Services

- **Cloud Load Balancing**: Global, anycast load balancing
- **Cloud CDN**: Content delivery integrated with Load Balancing
- **Google Kubernetes Engine (GKE)**: Managed Kubernetes with Autopilot mode
- **Cloud Run**: Serverless container platform
- **Cloud SQL**: Managed PostgreSQL/MySQL with HA replicas
- **Cloud Spanner**: Horizontally scalable relational database (global)
- **Bigtable**: Wide-column NoSQL for high-throughput workloads
- **Cloud Storage**: Object storage with multi-regional replication

## Multi-Region Patterns

GCP supports multi-regional deployments with Global Load Balancing routing
to the nearest healthy backend.

## Reference Architecture: Scalable Web Application

```
Users → Cloud Load Balancing → Cloud CDN → GKE Autopilot
                                                 ↓
                              Cloud Memorystore | Cloud SQL (HA)
```

## Security

- Identity-Aware Proxy for application-level access control
- Cloud Armor for DDoS and WAF
- Secret Manager for secrets
- VPC Service Controls for data exfiltration prevention
