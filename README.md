☁️ AWS Three-Tier Web Application

<p align="center">
  <strong>AWS Cloud Infrastructure</strong> &nbsp;•&nbsp;
  <strong>Amazon EC2</strong> &nbsp;•&nbsp;
  <strong>Amazon RDS</strong> &nbsp;•&nbsp;
  <strong>Python Flask</strong> &nbsp;•&nbsp;
  <strong>Nginx</strong>
</p>
<p align="center">
  <em>A hands-on cloud infrastructure project demonstrating web hosting, backend communication, database integration, and AWS networking.</em>
</p>

⸻

📌 01 | Project Overview

This project demonstrates the implementation of a three-tier web application using Amazon Web Services (AWS).

The application separates the web presentation layer, application processing layer, and database layer to demonstrate how cloud-based applications can be structured and managed.

Project objectives:

* Deploy web and application servers using Amazon EC2.
* Configure networking using Amazon VPC and subnets.
* Host a MySQL database using Amazon RDS.
* Configure communication between application components.
* Use Nginx as a web server and reverse proxy.
* Configure security groups and validate application connectivity.

⸻

🏗️ 02 | Architecture

<p align="center">
  <img src="diagrams/architecture.svg" alt="AWS Three-Tier Application Architecture" width="100%" />
</p>

Architecture Components

Tier	AWS / Technology	Purpose
Web Tier	Amazon EC2, Nginx	Hosts the frontend and handles incoming HTTP requests
Application Tier	Amazon EC2, Python Flask	Handles backend application logic and API requests
Database Tier	Amazon RDS, MySQL	Stores application data
Networking	Amazon VPC, Subnets, Internet Gateway	Provides network connectivity
Security	AWS Security Groups	Controls inbound traffic

⸻

⚙️ 03 | AWS Infrastructure Configuration

Component	Configuration
AWS Region	Asia Pacific (Sydney)
Region Code	ap-southeast-2
VPC Name	Three-Tier-Project-VPC
VPC CIDR	10.1.0.0/16
Web Server	Amazon Linux 2023 EC2
Application Server	Amazon Linux 2023 EC2
Database	Amazon RDS MySQL
Database Name	threetierdb
Web Server Private IP	10.1.1.156
Application Server Private IP	10.1.6.155

Subnet Configuration

Subnet	CIDR Block	Availability Zone
Public Subnet	10.1.1.0/24	ap-southeast-2a
Private App Subnet	10.1.2.0/24	ap-southeast-2a
Private DB Subnet	10.1.3.0/24	ap-southeast-2a
Private DB Subnet 2	10.1.4.0/24	ap-southeast-2b
Private Web Subnet	10.1.5.0/24	ap-southeast-2a
Public Subnet 2	10.1.6.0/24	ap-southeast-2b

⸻

💻 04 | Technologies Used

Technology	Usage
AWS VPC	Network isolation and configuration
Amazon EC2	Virtual server hosting
Amazon RDS	Managed MySQL database
Amazon Linux 2023	Server operating system
Nginx	Web server and reverse proxy
Python	Backend programming
Flask	REST API development
MySQL	Relational database
Linux	Server administration
Git & GitHub	Version control and documentation

⸻

🔐 05 | Security Configuration

Security groups were configured to control communication between the application components.

Security Group	Port	Purpose
ALB Security Group	80	HTTP inbound traffic
Web Server Security Group	22, 80	SSH administration and HTTP access
App Server Security Group	22, 5000	SSH administration and Flask backend communication
Database Security Group	3306	MySQL access from the application server security group

Security considerations:

* Database access is restricted through security group rules.
* SSH access is restricted to the configured administrator IP.
* Application credentials are stored outside the public repository.
* The RDS database is configured as not publicly accessible.

⸻

🖥️ 06 | Application Implementation

Web Tier

* Launched an Amazon EC2 instance using Amazon Linux 2023.
* Installed and configured Nginx.
* Created the frontend dashboard using HTML.
* Configured Nginx to forward backend API requests to the Flask application.

Application Tier

* Launched a separate Amazon EC2 instance.
* Developed the backend using Python Flask.
* Configured the application to communicate with the MySQL database.
* Created a systemd service to manage the Flask application.
* Verified that the application service restarts after failure.

Database Tier

* Created an Amazon RDS MySQL instance.
* Configured a DB subnet group.
* Created the application database threetierdb.
* Configured database connectivity through security groups.

⸻

🔗 07 | Backend API Endpoints

The Flask backend provides the following endpoints:

<table>
  <thead>
    <tr>
      <th align="center">HTTP Method</th>
      <th align="center">Endpoint</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><code>GET</code></td>
      <td align="center"><code>/</code></td>
      <td>Application dashboard</td>
    </tr>
    <tr>
      <td align="center"><code>GET</code></td>
      <td align="center"><code>/health</code></td>
      <td>Application health check</td>
    </tr>
    <tr>
      <td align="center"><code>GET</code></td>
      <td align="center"><code>/users</code></td>
      <td>Retrieve user records</td>
    </tr>
    <tr>
      <td align="center"><code>POST</code></td>
      <td align="center"><code>/users</code></td>
      <td>Register a user</td>
    </tr>
  </tbody>
</table>

⸻

📸 08 | Project Screenshots

The following screenshots document the AWS infrastructure and application implementation.

Application Dashboard

<p align="center">
  <img src="screenshots/application-dashboard.PNG" alt="Application Dashboard" width="90%" />
</p>

VPC Configuration

<p align="center">
  <img src="screenshots/vpc-configuration.PNG" alt="VPC Configuration" width="90%" />
</p>

EC2 Instances

<p align="center">
  <img src="screenshots/ec2-instances.PNG" alt="EC2 Instances" width="90%" />
</p>

RDS Database

<p align="center">
  <img src="screenshots/rds-database.PNG" alt="RDS Database" width="90%" />
</p>

Web Server Security Group

<p align="center">
  <img src="screenshots/web-security-group.PNG" alt="Web Server Security Group" width="90%" />
</p>

Application Server Security Group

<p align="center">
  <img src="screenshots/app-security-group.PNG" alt="Application Server Security Group" width="90%" />
</p>

Application Health Check

<p align="center">
  <img src="screenshots/application-health-check.PNG" alt="Application Health Check" width="90%" />
</p>

⸻

🧪 09 | Testing and Validation

The following application checks were performed:

1. Test	Result
2. Web dashboard accessibility	Verified
3. Backend health endpoint	Verified
4. Nginx reverse proxy	Verified
5. Flask application service	Verified
6. Application service restart	Verified
7. Valid email validation	Verified
8. Invalid email validation	Verified
9. Database connectivity	Tested

⸻

📂 10 | Project Structure

<details>
<summary><strong>View Repository Structure</strong></summary>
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
</details>

⸻

🚀 11 | Future Improvements

* Configure an Application Load Balancer.
* Implement a fully private application tier.
* Configure NAT Gateway or an alternative controlled outbound access method.
* Implement Auto Scaling.
* Add CloudWatch monitoring and alarms.
* Configure HTTPS using SSL/TLS.
* Improve deployment automation.

⸻

🎯 12 | Key Learning Outcomes

Through this project, I gained practical experience in:

* AWS cloud infrastructure deployment.
* VPC, subnet, and routing configuration.
* EC2 instance provisioning and Linux administration.
* Nginx configuration and reverse proxy implementation.
* Python Flask backend development.
* Amazon RDS and MySQL integration.
* Security group configuration.
* Application testing and troubleshooting.

⸻

📌 Project Status

Completed: Core web, application, and database integration with documented infrastructure and validation.

Future enhancements: Load balancing, private application networking, monitoring, and automation.

⸻

<p align="center">
  <strong>Built as a hands-on AWS Cloud Infrastructure project.</strong>
</p>
<p align="center">
  <em>Learning by building. Improving through practice.</em>
</p>
