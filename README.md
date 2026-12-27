AWS Three-Tier Web Application

A hands-on AWS cloud project demonstrating the deployment of a three-tier web application using Amazon EC2, Amazon RDS for MySQL, Nginx, Python Flask, and AWS networking services.

1. Project Overview

This project demonstrates a three-tier web application architecture:

* Web Tier: Nginx serves the frontend dashboard and works as a reverse proxy.
* Application Tier: Python Flask handles application logic and API requests.
* Database Tier: Amazon RDS for MySQL stores application data.

The infrastructure is deployed inside a custom Amazon VPC with configured subnets, route tables, and security groups.

2. Architecture Diagram

Application Flow

1. Users access the application through a web browser.
2. Nginx receives HTTP requests on port 80.
3. Nginx forwards application requests to Flask on port 5000.
4. Flask communicates with Amazon RDS MySQL on port 3306.

3. AWS Infrastructure

* Cloud Provider: Amazon Web Services (AWS)
* Region: Asia Pacific (Sydney) – ap-southeast-2
* VPC CIDR: 10.1.0.0/16
* Web Server: Amazon EC2 – Amazon Linux 2023
* Application Server: Amazon EC2 – Amazon Linux 2023
* Web Server Private IP: 10.1.1.156
* Application Server Private IP: 10.1.6.155
* Web Server Software: Nginx
* Backend Framework: Python Flask
* Database: Amazon RDS for MySQL

Network Ports

* HTTP: 80
* Flask Application: 5000
* MySQL: 3306

4. Technologies Used

* AWS VPC
* Amazon EC2
* Amazon RDS (MySQL)
* Security Groups
* Internet Gateway
* Amazon Linux 2023
* Linux
* Nginx
* Python
* Flask
* HTML
* CSS
* JavaScript
* systemd

5. Implementation Details

5.1 VPC and Networking

* Created a custom VPC with CIDR 10.1.0.0/16.
* Configured public and private subnets.
* Attached an Internet Gateway.
* Configured route tables and subnet associations.
* Implemented network access control using security groups.

5.2 Web Tier

* Launched an EC2 instance using Amazon Linux 2023.
* Installed and configured Nginx.
* Hosted the frontend dashboard.
* Configured Nginx as a reverse proxy to the Flask backend.

5.3 Application Tier

* Launched a separate EC2 instance.
* Installed Python and configured the Flask application.
* Created API endpoints to handle application requests.
* Configured the Flask application as a systemd service.
* Verified automatic service recovery after a process failure.

5.4 Database Tier

* Created an Amazon RDS MySQL database.
* Configured the database in private database subnets.
* Disabled public accessibility.
* Configured database access through the application server security group.

6. Application Features

* Web-based application dashboard.
* Flask backend API integration.
* User registration functionality.
* Email validation.
* MySQL database connectivity.
* Nginx reverse proxy.
* Application health-check endpoint.
* systemd service management.

7. API Endpoints

The Flask backend provides the following endpoints:

GET /

Purpose: Application dashboard.

GET /health

Purpose: Application health check.

GET /users

Purpose: Retrieve user records.

POST /users

Purpose: Register a user.

8. Security Implementation

* Restricted SSH access to the administrator’s IP address.
* Allowed HTTP traffic on port 80.
* Allowed application traffic on port 5000 from the Web Server Security Group.
* Allowed MySQL traffic on port 3306 from the Application Server Security Group.
* Configured RDS without public accessibility.
* Stored database configuration separately from application source code.

9. Project Screenshots

9.1 Application Dashboard

Open Application Dashboard Screenshot

9.2 VPC Configuration

Open VPC Configuration Screenshot

9.3 EC2 Instances

Open EC2 Instances Screenshot

9.4 RDS Database

Open RDS Database Screenshot

9.5 Web Server Security Group

Open Web Security Group Screenshot

9.6 Application Server Security Group

Open Application Security Group Screenshot

9.7 Application Health Check

Open Application Health Check Screenshot

10. Testing and Validation

The following tests were performed:

* Verified frontend dashboard accessibility.
* Tested Nginx reverse proxy communication with Flask.
* Tested application API endpoints.
* Verified valid and invalid email input handling.
* Tested database connectivity.
* Verified the application health-check endpoint.
* Checked systemd service status and automatic recovery.

11. Repository Structure

The repository is organized into the following folders and files:

* backend/ — Contains the Flask application.
    * app.py — Backend application source code.
* frontend/ — Contains the frontend application.
    * index.html — Web dashboard.
* diagrams/ — Contains architecture documentation.
    * architecture.mmd — Mermaid diagram source.
    * architecture.svg — Exported architecture diagram.
* docs/ — Contains project documentation.
    * deployment-and-configuration.md
    * testing-and-validation.md
    * resume-project-entry.md
* screenshots/ — Contains AWS configuration and application screenshots.
    * application-dashboard.png
    * vpc-configuration.png
    * ec2-instances.png
    * rds-database.png
    * web-security-group.png
    * app-security-group.png
    * application-health-check.png
* README.md — Main project documentation.

12. Future Improvements

* Move the application server into a private subnet.
* Configure an Application Load Balancer.
* Implement HTTPS using SSL/TLS.
* Configure private outbound connectivity where required.
* Implement monitoring and logging using Amazon CloudWatch.
* Improve availability through multi-AZ deployment.

13. Key Learning Outcomes

* AWS VPC and subnet configuration.
* EC2 provisioning and Linux administration.
* Security group configuration.
* Nginx installation and reverse proxy configuration.
* Python Flask application deployment.
* Amazon RDS MySQL configuration.
* Linux service management using systemd.
* Troubleshooting connectivity between application tiers.

14. Project Status

Completed: Initial three-tier application deployment and testing.

Future Scope: Improved network isolation, load balancing, HTTPS, and monitoring.

⸻

Author: Amulya S
