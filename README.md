☁️ AWS Three-Tier Web Application

<p align="center">
  <strong>Cloud Infrastructure | Web Hosting | Backend Development | Database Integration</strong>
</p>
<p align="center">
  AWS &nbsp;•&nbsp; EC2 &nbsp;•&nbsp; VPC &nbsp;•&nbsp; RDS &nbsp;•&nbsp; Python &nbsp;•&nbsp; Flask &nbsp;•&nbsp; Nginx
</p>

⸻

1. Project Overview

This project demonstrates the deployment of a three-tier web application using Amazon Web Services (AWS).

The application consists of three main components:

* Web Tier: Hosts the frontend and handles incoming HTTP requests using Nginx.
* Application Tier: Processes backend requests using Python Flask.
* Database Tier: Stores application data using Amazon RDS MySQL.

The project focuses on AWS infrastructure configuration, server administration, application deployment, database connectivity, and security.

⸻

2. Architecture Diagram

The following diagram illustrates the application architecture and communication between its components.

<p align="center">
  <img src="diagrams/architecture.svg" alt="AWS Three-Tier Architecture" width="850"/>
</p>

⸻

3. AWS Infrastructure Configuration

3.1 AWS Environment

Parameter	Configuration
Cloud Provider	Amazon Web Services
AWS Region	Asia Pacific (Sydney)
Region Code	ap-southeast-2
VPC Name	Three-Tier-Project-VPC
VPC CIDR	10.1.0.0/16
Operating System	Amazon Linux 2023

3.2 VPC Subnet Configuration

Subnet Name	CIDR Block	Availability Zone
Public Subnet	10.1.1.0/24	ap-southeast-2a
Private App Subnet	10.1.2.0/24	ap-southeast-2a
Private DB Subnet	10.1.3.0/24	ap-southeast-2a
Private DB Subnet 2	10.1.4.0/24	ap-southeast-2b
Private Web Subnet	10.1.5.0/24	ap-southeast-2a
Public Subnet 2	10.1.6.0/24	ap-southeast-2b

3.3 Compute and Database Resources

Resource	Details
Web Server	Amazon EC2
Web Server Private IP	10.1.1.156
Application Server	Amazon EC2
Application Server Private IP	10.1.6.155
Database Service	Amazon RDS
Database Engine	MySQL
Database Name	threetierdb
Database Port	3306

⸻

4. Technology Stack

Category	Technology	Purpose
Cloud Platform	AWS	Cloud infrastructure
Networking	Amazon VPC	Network configuration
Compute	Amazon EC2	Virtual server hosting
Database Service	Amazon RDS	Managed database hosting
Database	MySQL	Data storage
Operating System	Amazon Linux 2023	Server operating system
Web Server	Nginx	Web hosting and reverse proxy
Programming Language	Python	Backend development
Framework	Flask	API development
Frontend	HTML	User interface
Version Control	Git and GitHub	Source code management

⸻

5. Security Configuration

AWS Security Groups were configured to control communication between the application components.

5.1 Security Group Rules

Security Group	Port	Protocol	Purpose
ALB Security Group	80	TCP	HTTP inbound traffic
Web Server Security Group	22	TCP	SSH administration
Web Server Security Group	80	TCP	HTTP access
App Server Security Group	22	TCP	SSH administration
App Server Security Group	5000	TCP	Flask backend communication
Database Security Group	3306	TCP	MySQL database access

5.2 Security Practices

* Restricted SSH access to the configured administrator IP.
* Configured database access through the application server security group.
* Kept the RDS database non-publicly accessible.
* Stored database credentials outside the public GitHub repository.
* Configured security group rules for application communication.

⸻

6. Application Implementation

6.1 Web Tier

* Launched an EC2 instance using Amazon Linux 2023.
* Installed and configured Nginx.
* Created the frontend dashboard using HTML.
* Configured Nginx as a reverse proxy.
* Forwarded backend requests to the Flask application.

6.2 Application Tier

* Launched a separate EC2 instance.
* Developed the backend application using Python Flask.
* Implemented API endpoints.
* Configured connectivity with the MySQL database.
* Created a systemd service to manage the Flask application.
* Verified automatic service recovery after process failure.

6.3 Database Tier

* Created an Amazon RDS MySQL instance.
* Configured a DB subnet group.
* Created the threetierdb database.
* Configured database connectivity through security groups.
* Kept the database inaccessible from the public internet.

⸻

7. Backend API Endpoints

The Flask backend provides the following endpoints:

HTTP Method	Endpoint	Description
GET	/	Application dashboard
GET	/health	Application health check
GET	/users	Retrieve user records
POST	/users	Register a user

⸻

8. Project Screenshots

The following screenshots document the AWS infrastructure and application deployment.

8.1 Application Dashboard

<p align="center">
  <img src="screenshots/application-dashboard.PNG" alt="Application Dashboard" width="800"/>
</p>

8.2 VPC Configuration

<p align="center">
  <img src="screenshots/vpc-configuration.PNG" alt="VPC Configuration" width="800"/>
</p>

8.3 EC2 Instances

<p align="center">
  <img src="screenshots/ec2-instances.PNG" alt="EC2 Instances" width="800"/>
</p>

8.4 RDS Database

<p align="center">
  <img src="screenshots/rds-database.PNG" alt="RDS Database" width="800"/>
</p>

8.5 Web Server Security Group

<p align="center">
  <img src="screenshots/web-security-group.PNG" alt="Web Server Security Group" width="800"/>
</p>

8.6 Application Server Security Group

<p align="center">
  <img src="screenshots/app-security-group.PNG" alt="Application Server Security Group" width="800"/>
</p>

8.7 Application Health Check

<p align="center">
  <img src="screenshots/application-health-check.PNG" alt="Application Health Check" width="800"/>
</p>

⸻

9. Testing and Validation

Test Case	Validation
Web dashboard accessibility	Verified
Backend health endpoint	Verified
Nginx reverse proxy	Verified
Flask application service	Verified
Automatic service recovery	Verified
Valid email validation	Verified
Invalid email validation	Verified
Database connectivity	Tested

⸻

10. Repository Structure

The project files are organized as follows:

aws-three-tier-web-application/
│
├── backend/
│   └── app.py
│
├── frontend/
│   └── index.html
│
├── diagrams/
│   ├── architecture.mmd
│   └── architecture.svg
│
├── docs/
│   ├── deployment-and-configuration.md
│   ├── testing-and-validation.md
│   └── resume-project-entry.md
│
├── screenshots/
│   ├── application-dashboard.PNG
│   ├── vpc-configuration.PNG
│   ├── ec2-instances.PNG
│   ├── rds-database.PNG
│   ├── web-security-group.PNG
│   ├── app-security-group.PNG
│   └── application-health-check.PNG
│
└── README.md

⸻

11. Future Enhancements

* Configure an Application Load Balancer.
* Move the application server into a private subnet.
* Configure controlled outbound internet access.
* Implement Auto Scaling.
* Integrate Amazon CloudWatch monitoring.
* Configure HTTPS using SSL/TLS.
* Explore automated deployment.

⸻

12. Key Learning Outcomes

Through this hands-on project, I gained practical experience in:

* AWS cloud infrastructure deployment.
* VPC and subnet configuration.
* EC2 provisioning and Linux administration.
* Nginx configuration and reverse proxy implementation.
* Python Flask backend development.
* Amazon RDS and MySQL integration.
* AWS Security Group configuration.
* Application testing and troubleshooting.

⸻

Project Status

Core application deployment and integration completed.

Future scope: Load balancing, private application networking, monitoring, and automation.

<p align="center">
  <strong>Built as a hands-on AWS Cloud Infrastructure project.</strong>
</p>
<p align="center">
  <em>Learning by building. Improving through practice.</em>
</p>
