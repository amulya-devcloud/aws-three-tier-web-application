☁️ AWS Three-Tier Web Application

<p align="center">
  <img src="https://img.shields.io/badge/AWS-Cloud%20Infrastructure-orange?style=for-the-badge&logo=amazonaws" />
  <img src="https://img.shields.io/badge/EC2-Compute-orange?style=for-the-badge&logo=amazonec2" />
  <img src="https://img.shields.io/badge/RDS-MySQL-blue?style=for-the-badge&logo=amazonrds" />
  <img src="https://img.shields.io/badge/Python-Flask-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Nginx-Web%20Server-green?style=for-the-badge&logo=nginx" />
</p>
<p align="center">
  <strong>Design • Deploy • Configure • Validate</strong>
  <br/>
  A hands-on cloud infrastructure project built on Amazon Web Services.
</p>

⸻

🌐 01 | Project Overview

This project demonstrates the design, deployment, and configuration of a three-tier web application architecture using Amazon Web Services (AWS).

The application separates the web, application, and database layers to demonstrate practical experience in cloud infrastructure provisioning, networking, application hosting, database connectivity, and security configuration.

<p align="center">
  <img src="https://img.shields.io/badge/Architecture-Three--Tier-6f42c1?style=flat-square" />
  <img src="https://img.shields.io/badge/Platform-AWS-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/Status-Initial%20Deployment%20Complete-2ea44f?style=flat-square" />
</p>

Architecture Layers

Layer	Technology	Responsibility
🌐 Web Tier	EC2, Nginx	Frontend hosting and reverse proxy
⚙️ Application Tier	EC2, Python Flask	Backend processing and API handling
🗄️ Database Tier	Amazon RDS, MySQL	Application data storage

⸻

🏗️ 02 | System Architecture

<p align="center">
  <img src="diagrams/architecture.svg" alt="AWS Three-Tier Architecture" width="850"/>
</p>

Request Flow

1. User accesses the application through a web browser.
2. Nginx receives incoming HTTP requests on port 80.
3. Nginx forwards application requests to Flask on port 5000.
4. Flask communicates with Amazon RDS MySQL on port 3306.
5. The application processes the request and returns a response.

⸻

☁️ 03 | AWS Infrastructure

Component	Configuration
Cloud Provider	Amazon Web Services
Region	Asia Pacific (Sydney)
Region Code	ap-southeast-2
VPC Name	Three-Tier-Project-VPC
VPC CIDR	10.1.0.0/16
Web EC2 Private IP	10.1.1.156
Application EC2 Private IP	10.1.6.155
Operating System	Amazon Linux 2023
Database Service	Amazon RDS for MySQL
Database Name	threetierdb
Web Server	Nginx
Backend Framework	Python Flask

Network Configuration

Service	Port	Protocol
HTTP	80	TCP
SSH	22	TCP
Flask	5000	TCP
MySQL	3306	TCP

⸻

🛠️ 04 | Technology Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=aws,linux,python,flask,nginx,mysql,html,css,js&perline=9" alt="Technology stack icons"/>
</p>

Category	Technologies
Cloud Platform	AWS
Compute	Amazon EC2
Networking	VPC, Subnets, Route Tables, Internet Gateway
Database	Amazon RDS, MySQL
Security	AWS Security Groups
Operating System	Amazon Linux 2023
Web Server	Nginx
Backend	Python, Flask
Frontend	HTML, CSS, JavaScript
Administration	Linux, systemd

⸻

⚙️ 05 | Implementation and Configuration

5.1 VPC and Networking

* Created a custom VPC with CIDR block 10.1.0.0/16.
* Configured public and private subnets.
* Attached an Internet Gateway to the VPC.
* Configured route tables and subnet associations.
* Configured security groups to control communication between application components.

5.2 Web Server Deployment

* Launched an EC2 instance using Amazon Linux 2023.
* Installed and configured Nginx.
* Hosted the frontend dashboard.
* Configured Nginx as a reverse proxy to the Flask backend.

5.3 Application Server Deployment

* Launched a separate EC2 instance.
* Installed Python and configured Flask.
* Implemented backend API endpoints.
* Configured Flask as a systemd service.
* Verified service recovery after terminating the application process.

5.4 Database Configuration

* Created an Amazon RDS MySQL database.
* Configured a DB subnet group using private database subnets.
* Disabled public accessibility.
* Configured database access through the application server security group.

⸻

✨ 06 | Application Features

Feature	Description
Web Dashboard	Browser-based application interface
Backend Integration	Flask API connectivity
User Registration	User registration functionality
Email Validation	Valid and invalid email input handling
Database Integration	MySQL database connectivity
Reverse Proxy	Nginx to Flask communication
Health Check	Application health endpoint
Service Management	systemd service configuration

⸻

🔗 07 | Backend API Endpoints

HTTP Method	Endpoint	Description
GET	/	Application dashboard
GET	/health	Application health check
GET	/users	Retrieve user records
POST	/users	Register a user

⸻

🔐 08 | Security Configuration

Security groups were configured to control communication between the infrastructure components.

Security Group	Allowed Traffic	Source
Web Server SG	HTTP 80	0.0.0.0/0
Web Server SG	SSH 22	Administrator IP
Application Server SG	TCP 5000	Web Server SG
Application Server SG	SSH 22	Administrator IP
Database SG	MySQL 3306	Application Server SG

Additional security measures

* Restricted SSH access to the administrator’s IP address.
* Configured RDS without public accessibility.
* Stored database configuration separately from application source code.
* Used security group references to control application and database communication.

⸻

📸 09 | Project Screenshots

<p align="center">
  <strong>Real implementation evidence from the AWS environment</strong>
</p>

01. Application Dashboard

<p align="center">
  <img src="screenshots/application-dashboard.png" alt="Application Dashboard" width="850"/>
  <br/>
  <a href="screenshots/application-dashboard.png">↗ View Full Screenshot</a>
</p>

02. VPC Configuration

<p align="center">
  <img src="screenshots/vpc-configuration.png" alt="VPC Configuration" width="850"/>
  <br/>
  <a href="screenshots/vpc-configuration.png">↗ View Full Screenshot</a>
</p>

03. EC2 Instances

<p align="center">
  <img src="screenshots/ec2-instances.png" alt="EC2 Instances" width="850"/>
  <br/>
  <a href="screenshots/ec2-instances.png">↗ View Full Screenshot</a>
</p>

04. RDS Database

<p align="center">
  <img src="screenshots/rds-database.png" alt="RDS Database" width="850"/>
  <br/>
  <a href="screenshots/rds-database.png">↗ View Full Screenshot</a>
</p>

05. Web Server Security Group

<p align="center">
  <img src="screenshots/web-security-group.png" alt="Web Security Group" width="850"/>
  <br/>
  <a href="screenshots/web-security-group.png">↗ View Full Screenshot</a>
</p>

06. Application Server Security Group

<p align="center">
  <img src="screenshots/app-security-group.png" alt="Application Security Group" width="850"/>
  <br/>
  <a href="screenshots/app-security-group.png">↗ View Full Screenshot</a>
</p>

07. Application Health Check

<p align="center">
  <img src="screenshots/application-health-check.png" alt="Application Health Check" width="850"/>
  <br/>
  <a href="screenshots/application-health-check.png">↗ View Full Screenshot</a>
</p>

⸻

🧪 10 | Testing and Validation

The following validation activities were performed:

* Verified frontend accessibility through a web browser.
* Tested Nginx reverse proxy communication with Flask.
* Tested backend API endpoints.
* Validated accepted and rejected email inputs.
* Verified application database connectivity.
* Tested the application health-check endpoint.
* Checked systemd service status.
* Verified automatic service recovery after a process failure.

⸻

📂 11 | Repository Structure

<details>
<summary><strong>📁 Explore Project Files and Directories</strong></summary>
<ul>
  <li><strong>backend/</strong>
    <ul><li>app.py — Flask backend application</li></ul>
  </li>
  <li><strong>frontend/</strong>
    <ul><li>index.html — Frontend dashboard</li></ul>
  </li>
  <li><strong>diagrams/</strong>
    <ul>
      <li>architecture.mmd — Mermaid diagram source</li>
      <li>architecture.svg — Exported architecture diagram</li>
    </ul>
  </li>
  <li><strong>docs/</strong>
    <ul>
      <li>deployment-and-configuration.md</li>
      <li>testing-and-validation.md</li>
      <li>resume-project-entry.md</li>
    </ul>
  </li>
  <li><strong>screenshots/</strong>
    <ul>
      <li>application-dashboard.png</li>
      <li>vpc-configuration.png</li>
      <li>ec2-instances.png</li>
      <li>rds-database.png</li>
      <li>web-security-group.png</li>
      <li>app-security-group.png</li>
      <li>application-health-check.png</li>
    </ul>
  </li>
  <li><strong>README.md</strong> — Main project documentation</li>
</ul>
</details>

⸻

🚀 12 | Future Enhancements

* Move the application server into a private subnet.
* Configure an Application Load Balancer.
* Implement HTTPS using SSL/TLS.
* Configure private outbound connectivity where required.
* Implement monitoring and logging using Amazon CloudWatch.
* Improve availability through multi-AZ deployment.

⸻

🎯 13 | Key Learning Outcomes

* AWS cloud infrastructure provisioning.
* VPC, subnet, and route table configuration.
* EC2 deployment and Linux administration.
* Security group configuration.
* Nginx installation and reverse proxy configuration.
* Python Flask application deployment.
* Amazon RDS MySQL configuration.
* Backend and database connectivity troubleshooting.
* Linux service management using systemd.

⸻

📌 Project Status

<p align="center">
  <img src="https://img.shields.io/badge/Deployment-Completed-success?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Testing-Completed-success?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Enhancements-Planned-blue?style=for-the-badge"/>
</p>

Initial three-tier application deployment and testing completed.

Future development will focus on improved network isolation, load balancing, HTTPS, and infrastructure monitoring.

⸻

👩‍💻 Author

<p align="center">
  <strong>Amulya S</strong>
  <br/>
  Cloud Computing | AWS | Linux | Python
  <br/><br/>
  <em>Building practical cloud infrastructure skills through hands-on projects.</em>
</p>
