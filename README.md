AWS Three-Tier Web Application

A cloud-hosted user management application deployed using Amazon Web Services (AWS).

1. Project Overview

Designed and deployed a three-tier web application on AWS to demonstrate cloud infrastructure provisioning, network segmentation, application deployment, database connectivity, and secure communication between application layers.

The application allows users to register through a web dashboard and view registered user records stored in a MySQL database.

2. Architecture

The solution follows a three-tier architecture:

* Presentation Tier: Nginx web server hosted on Amazon EC2, serving a responsive HTML, CSS, and JavaScript dashboard.
* Application Tier: Python Flask REST API hosted on a separate Amazon EC2 instance.
* Database Tier: Amazon RDS for MySQL, storing application user records.

Application request flow:

Browser → Nginx Web Server → Flask REST API → Amazon RDS MySQL

3. AWS Infrastructure

Component	Configuration
Region	Asia Pacific (Sydney)
VPC	Three-Tier-Project-VPC
VPC CIDR	10.1.0.0/16
Web EC2	10.1.1.156
Application EC2	10.1.6.155
Web server	Nginx
Backend	Python Flask
Database	Amazon RDS MySQL
Operating system	Amazon Linux 2023

Network segmentation

The VPC contains separate public and private subnets for the application components.

* Web EC2: Public subnet, 10.1.1.0/24.
* Application EC2: Public subnet, 10.1.6.0/24.
* Database: Private DB subnets, 10.1.3.0/24 and 10.1.4.0/24.
* Internet Gateway: Attached to the VPC for public subnet internet connectivity.
* RDS public accessibility: Disabled.

Note: The application EC2 is currently deployed in a public subnet, but its API traffic is restricted through security group rules. The database remains in private subnets.

4. AWS Services and Technologies

* Amazon VPC
* Amazon EC2
* Amazon RDS for MySQL
* Security Groups
* Internet Gateway
* Route Tables and Subnets
* Nginx
* Python and Flask
* HTML, CSS and JavaScript
* Linux (Amazon Linux 2023)
* systemd

5. Application Features

* User registration through a web dashboard.
* Display of registered users from MySQL.
* REST API endpoints for retrieving and registering users.
* Email validation at both frontend and backend levels.
* Persistent database storage.
* Nginx reverse proxy configuration.
* Flask application managed as a systemd service.

6. Security Implementation

* Separate security groups for web, application and database tiers.
* Application API port 5000 accepts traffic from the web server security group.
* MySQL port 3306 accepts traffic from the application server security group.
* Database is not publicly accessible.
* Database credentials are stored in a protected environment file rather than hardcoded in the application source code.
* SSH access is restricted to the administrator’s permitted IP address.

7. Deployment and Configuration

1. Created a custom VPC and configured subnets.
2. Attached an Internet Gateway and configured public routing.
3. Created security groups to control communication between tiers.
4. Launched separate EC2 instances for the web and application layers.
5. Installed and configured Nginx on the web server.
6. Developed a Python Flask application on the application server.
7. Created an Amazon RDS MySQL database in private subnets.
8. Configured database connectivity using environment variables.
9. Configured Nginx as a reverse proxy to the Flask API.
10. Configured Flask to run continuously using systemd.
11. Tested user registration and database persistence through the dashboard.

8. Testing and Validation

The following application tests were performed:

* Verified the web dashboard loads successfully.
* Verified the Flask application health endpoint.
* Verified Nginx-to-Flask API communication.
* Tested user registration.
* Tested retrieval of registered users from MySQL.
* Verified invalid email addresses are rejected.
* Verified valid email addresses are accepted.
* Tested Flask service automatic restart after process termination.

9. Challenges and Troubleshooting

During implementation, the following issues were identified and resolved:

* Corrected Nginx reverse proxy configuration to communicate with the application EC2 private IP.
* Resolved database authentication issues through environment configuration.
* Configured Flask as a systemd service for automatic restart.
* Corrected email validation in both frontend and backend.
* Resolved Python indentation and syntax errors during application updates.

10. Project Outcome

Successfully deployed a functional three-tier web application on AWS, demonstrating practical experience with cloud networking, EC2 configuration, Nginx, Flask API development, RDS connectivity, security groups, Linux service management, and application troubleshooting.

11. Future Improvements

* Move the application tier into a private subnet.
* Introduce an Application Load Balancer.
* Configure private outbound connectivity without exposing application instances.
* Implement HTTPS using TLS certificates.
* Add monitoring and centralized logging.
* Explore high availability and automated deployment.

Author

Cloud Computing and AWS Practical Project

Technologies: AWS | Linux | Python | Flask | Nginx | MySQL