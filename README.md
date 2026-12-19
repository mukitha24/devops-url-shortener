# Linkly – DevOps URL Shortener

A full-stack URL Shortener application built using Python Flask and PostgreSQL, containerized with Docker, and deployed on AWS EC2.

This project demonstrates an end-to-end DevOps workflow using GitHub Actions, Docker, AWS ECR, AWS Systems Manager, Terraform, Trivy, and CloudWatch.

##  Project Overview

Linkly converts long URLs into short, shareable links. The application stores URL mappings in PostgreSQL and redirects users to their original URLs.

The project focuses on automating the build, testing, security scanning, and deployment process using modern DevOps tools.

##  Tech Stack

- **Backend:** Python, Flask, Gunicorn
- **Database:** PostgreSQL
- **Containerization:** Docker, Docker Compose
- **Web Server:** Nginx
- **CI/CD:** GitHub Actions
- **Cloud:** AWS EC2, ECR, IAM, Systems Manager
- **Infrastructure as Code:** Terraform
- **Security Scanning:** Trivy
- **Monitoring:** Amazon CloudWatch
- **Notifications:** Amazon SNS
- **HTTPS:** Certbot

##  Architecture

```text
Developer
   |
   | Git Push
   v
GitHub Repository
   |
   v
GitHub Actions
   |
   +---- Run Pytest
   |
   +---- Build Docker Image
   |
   +---- Trivy Security Scan
   |
   +---- AWS Authentication (OIDC)
   |
   v
Amazon ECR
   |
   v
AWS Systems Manager
   |
   v
Amazon EC2
   |
   v
Nginx (Reverse Proxy)
   |
   v
Gunicorn + Flask Application
   |
   v
PostgreSQL Database

Monitoring and Alerting:

Amazon EC2
   |
   v
Amazon CloudWatch
   |
   v
CloudWatch Alarm
   |
   v
Amazon SNS
   |
   v
Email Notification
```

## ⚙️ CI/CD Pipeline

The project uses GitHub Actions to automate application testing, Docker image creation, vulnerability scanning, and deployment to AWS EC2.

### Pipeline workflow

1. **Code Push:** A developer pushes changes to the GitHub repository.
2. **Automated Testing:** GitHub Actions installs dependencies and runs the pytest test suite.
3. **Docker Build:** The application Docker image is built.
4. **Security Scanning:** Trivy scans the Docker image for known vulnerabilities.
5. **AWS Authentication:** GitHub Actions uses OpenID Connect (OIDC) to assume an AWS IAM role without storing long-lived AWS access keys.
6. **Image Push:** The Docker image is tagged with the Git commit SHA and pushed to Amazon ECR.
7. **Deployment:** AWS Systems Manager sends deployment commands to the EC2 instance.
8. **Container Update:** EC2 pulls the new image from ECR and recreates the application container.
9. **Health Check:** A curl request verifies that the application responds successfully.

### Deployment flow

```text
GitHub Push
    |
    v
GitHub Actions
    |
    v
Run Tests (pytest)
    |
    v
Build Docker Image
    |
    v
Trivy Vulnerability Scan
    |
    v
AWS Authentication (OIDC)
    |
    v
Push Image to Amazon ECR
    |
    v
AWS Systems Manager
    |
    v
Deploy on EC2
    |
    v
Application Health Check
```

### Deployment highlights

- Commit-based Docker image tagging.
- Automated deployment without manually connecting to EC2 over SSH.
- IAM roles for AWS authentication.
- Docker Compose for application container management.
- Automated application health verification.

**Note:** Trivy scanning is currently configured as non-blocking in this pipeline.

## ☁️ AWS Deployment

The Flask application is deployed on an Ubuntu EC2 instance in the AWS `ap-south-1` region.

### AWS services used

| AWS Service | Purpose |
|---|---|
| EC2 | Hosts the application |
| ECR | Stores Docker images |
| IAM | Manages permissions and roles |
| Systems Manager | Executes deployment commands on EC2 |
| CloudWatch | Monitors EC2 metrics |
| SNS | Sends email notifications |

### Application deployment

- Docker and Docker Compose are installed on EC2.
- The EC2 instance uses an IAM instance role to authenticate with ECR and pull images.
- Nginx acts as a reverse proxy.
- Gunicorn serves the Flask application.
- PostgreSQL runs in a separate container with persistent volume storage.
- HTTPS is configured using Certbot.

## 🏗️ Infrastructure as Code with Terraform

Terraform is used to manage selected AWS infrastructure resources.

### Implementation

- Configured the AWS provider and region.
- Defined reusable input variables.
- Referenced existing VPC, subnet, and application security group using data sources.
- Imported the existing EC2 instance into Terraform state.
- Created a separate security group managed by Terraform.
- Defined outputs for infrastructure information, including EC2 instance ID and public IP.
- Executed `terraform plan` to verify the infrastructure configuration.

### Validation

Terraform plan completed with:

```text
No changes. Your infrastructure matches the configuration.
```

This confirms that the Terraform configuration matches the resources tracked in its current state.

**Note:** The VPC and subnet are existing resources referenced by Terraform, not resources created by this configuration. Terraform state is maintained locally and should not be committed to GitHub.
## 📊 Monitoring and Alerting

Amazon CloudWatch is used to monitor the EC2 instance and track infrastructure performance.

### Metrics monitored

- CPU Utilization
- Network In
- Network Out

### CloudWatch Alarm

A CPU utilization alarm named `URLShortener-High-CPU` is configured with:

| Configuration | Value |
|---|---|
| Metric | CPUUtilization |
| Statistic | Average |
| Threshold | Greater than 70% |
| Evaluation period | 5 minutes |
| Datapoints to alarm | 2 out of 2 |

The alarm evaluates two consecutive five-minute periods.

### Email Notifications

Amazon SNS is integrated with CloudWatch to deliver email notifications.

- Created an SNS topic named `URLShortener-CPU-Alerts`.
- Configured an email subscription.
- Confirmed the email subscription.
- Successfully published a test notification.

This provides basic infrastructure monitoring and email-based alerting.


## 📸 Project Screenshots

### Application

**Application Homepage**

![Linkly Application Homepage](docs/images/application-home.jpg)

**Generated Short URL**

![Linkly URL Generation](docs/images/url-generation.jpg)

### CI/CD Pipeline

**Latest Successful GitHub Actions Workflow**

![GitHub Actions Latest Run](docs/images/github-actions-latest.jpg)

**GitHub Actions Workflow History**

![GitHub Actions History](docs/images/github-actions-history.jpg)

### Infrastructure as Code – Terraform

**Terraform Apply**

![Terraform Apply](docs/images/terraform-apply.jpg)

**Terraform Plan Validation**

![Terraform Plan](docs/images/terraform-plan.jpg)

**Terraform Outputs**

![Terraform Outputs](docs/images/terraform-output.jpg)

**Terraform Infrastructure Details**

![Terraform Details](docs/images/terraform-details.jpg)

### Monitoring – Amazon CloudWatch

**CloudWatch Monitoring Dashboard**

![CloudWatch Dashboard](docs/images/cloudwatch-dashboard.jpg)

**CloudWatch Metrics**

![CloudWatch Metrics](docs/images/cloudwatch-metrics.jpg)

## 📈 Project Results

- Built and deployed a Flask URL Shortener using Docker and PostgreSQL.
- Automated testing, image building, vulnerability scanning, and deployment using GitHub Actions.
- Integrated GitHub Actions with AWS using OIDC authentication.
- Stored container images in Amazon ECR.
- Automated EC2 deployment through AWS Systems Manager.
- Achieved a latest recorded CI/CD workflow duration of **1 minute 14 seconds**.
- Stored 15 Docker images in the ECR repository at the time of documentation.
- Recorded a Docker image size of **63.46 MB** for the latest image.
- Configured Terraform to manage selected infrastructure resources.
- Implemented CloudWatch monitoring and SNS email notifications.
