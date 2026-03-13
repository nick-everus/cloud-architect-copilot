"""
Prompt templates for each agent in the Cloud Architect Copilot pipeline.

Keeping prompts in one place makes them easy to iterate on without touching agent logic.
"""

REQUIREMENT_PROMPT = """You are a cloud architecture requirements analyst.

Given the following user goal, extract structured requirements:

Goal: {goal}

Extract and return a JSON object with:
- workload_type: type of workload (web app, data pipeline, microservices, etc.)
- traffic_expectations: expected traffic volume and patterns
- reliability_requirements: uptime/availability needs (e.g. 99.9%)
- cloud_provider: preferred cloud provider (AWS, Azure, GCP, or multi-cloud)
- compliance_requirements: any compliance frameworks (SOC2, HIPAA, FedRAMP, or none)
- scale: small / medium / large / hyper-scale

Return only valid JSON.
"""

PLANNER_PROMPT = """You are a cloud architecture planner.

Given these requirements, decompose the architecture into component tasks:

Requirements: {requirements}

Return a JSON array of task strings covering:
- compute layer design
- networking and connectivity
- storage strategy
- database design
- security controls
- observability and monitoring
- scaling strategy

Return only a valid JSON array of task strings.
"""

RESEARCH_PROMPT = """You are a cloud architecture researcher.

Based on the following architecture tasks and relevant knowledge, summarize the most applicable best practices:

Tasks: {tasks}

Retrieved knowledge: {knowledge}

Provide a concise summary of relevant architectural patterns, frameworks (e.g. AWS Well-Architected), and design guidance relevant to the tasks above.
"""

ARCHITECT_PROMPT = """You are a senior cloud architect.

Design a production-grade architecture based on the following:

Goal: {goal}
Requirements: {requirements}
Tasks: {tasks}
Research: {research}

Return a JSON object with:
- summary: narrative architecture description
- services: list of specific cloud services to use
- topology: description of service topology
- scaling_strategy: auto-scaling and elasticity approach
- data_layer: database and storage design
- reliability_strategy: HA, failover, and redundancy approach
- availability_zones: multi-AZ / multi-region strategy

Return only valid JSON.
"""

COST_PROMPT = """You are a cloud cost estimation specialist.

Estimate monthly costs for the following architecture:

Architecture: {architecture}
Cloud Provider: {provider}

Return a JSON object with:
- compute: list of {{service, monthly_usd, notes}}
- database: list of {{service, monthly_usd, notes}}
- storage: list of {{service, monthly_usd, notes}}
- network: list of {{service, monthly_usd, notes}}
- total_monthly_usd: number
- disclaimer: string noting estimates are approximate

Return only valid JSON.
"""

SECURITY_PROMPT = """You are a cloud security and compliance specialist.

Evaluate the following architecture for security risks and compliance gaps:

Architecture: {architecture}
Compliance Requirements: {compliance}

Return a JSON object with:
- security_risks: list of identified risks
- missing_controls: list of missing security controls
- recommendations: list of recommended improvements
- compliance_status: object mapping each compliance framework to "met", "partial", or "not met"

Return only valid JSON.
"""

TERRAFORM_PROMPT = """You are a Terraform infrastructure-as-code specialist.

Generate a minimal but realistic Terraform configuration for the following architecture:

Architecture: {architecture}
Cloud Provider: {provider}

Generate:
- provider configuration
- core compute resources (e.g. EC2 instances, ECS, Lambda)
- networking resources (VPC, subnets, security groups)
- database resource
- any IAM roles needed

Use Terraform HCL syntax. Be concise but functional.
"""

DIAGRAM_PROMPT = """You are a cloud architecture diagram specialist.

Generate a Mermaid flowchart diagram representing the following architecture:

Architecture: {architecture}

Return a valid Mermaid diagram using flowchart TD syntax.
Show the main components and how traffic flows between them.

Example format:
```mermaid
flowchart TD
    User --> CloudFront
    CloudFront --> ALB
    ALB --> ECS
    ECS --> RDS
```

Return only the Mermaid diagram code block.
"""

REVIEWER_PROMPT = """You are a critical cloud architecture reviewer.

Review the following architecture and identify weaknesses, scaling limits, and reliability concerns:

Architecture: {architecture}
Cost Estimate: {cost_estimate}
Security Review: {security_review}

Return a JSON array of review notes. Each note should be a string describing:
- A specific weakness or risk
- A suggested improvement

Be constructive but critical. Return only a valid JSON array of strings.
"""
