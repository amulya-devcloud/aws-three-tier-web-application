Deployment and Configuration

1. Project Overview

This project implements a three-tier web application using Amazon Web Services (AWS). The application uses a web tier, an application tier, and a database tier.

AWS Region: Asia Pacific (Sydney) – ap-southeast-2

2. AWS Infrastructure

VPC Configuration

* VPC Name: Three-Tier-Project-VPC
* CIDR Block: 10.1.0.0/16
* Internet Gateway: Three-Tier-IGW
* Public Route Table: Public-Route-Table

Subnet Configuration

Subnet	CIDR Block	Purpose
Public-Subnet	10.1.1.0/24	Web EC2
Private-App-Subnet	10.1.2.0/24	Reserved for application tier
Private-DB-Subnet	10.1.3.0/24	Database
Private-DB-Subnet-2	10.1.4.0/24	Database
Private-Web-Subnet	10.1.5.0/24	Reserved
Public-Subnet-2	10.1.6.0/24	Application EC2

The web and application EC2 instances currently run in public subnets. The RDS database uses private database subnets.

3. Web Tier Deployment

* EC2 Instance: Three-Tier-Web-Server
* Operating System: Amazon Linux 2023
* Web Server: Nginx
* HTTP Port: 80
* Private IP: 10.1.1.156

Nginx serves the frontend dashboard and forwards API requests to the Flask application server.

Frontend location:

/usr/share/nginx/html/index.html

4. Application Tier Deployment

* EC2 Instance: Three-Tier-App-Server
* Operating System: Amazon Linux 2023
* Application Framework: Python Flask
* Application Port: 5000
* Private IP: 10.1.6.155

The Flask application provides the following API endpoints:

* / – Application status
* /health – Health check
* /users – Retrieve registered users
* /users (POST) – Register a new user

The application runs as a systemd service for automatic startup and restart management.

5. Database Tier Configuration

* Service: Amazon RDS
* Database Engine: MySQL
* Database Name: threetierdb
* Database Port: 3306
* Database Instance: three-tier-database
* Public Access: Disabled

The application connects to the database using environment variables. Database credentials are stored separately and are not included in the project repository.

6. Security Configuration

Security groups control communication between the application components.

* Web Server: Allows HTTP traffic on port 80.
* Application Server: Allows TCP traffic on port 5000 from the Web Server security group.
* Database: Allows MySQL traffic on port 3306 from the Application Server security group.
* SSH access is restricted to the configured administrator IP address.

7. Nginx Reverse Proxy

Nginx forwards application API requests to the Flask server using its private IP address.

Backend destination:

10.1.6.155:5000

This allows users to access the frontend through the web server without directly exposing the application API port to the internet.

8. Application Deployment

The deployment process included:

1. Creating a custom VPC and configuring subnets.
2. Attaching an Internet Gateway.
3. Configuring route tables.
4. Creating security groups.
5. Launching the Web and Application EC2 instances.
6. Installing and configuring Nginx on the Web EC2 instance.
7. Deploying the Flask application on the Application EC2 instance.
8. Configuring the MySQL database using Amazon RDS.
9. Connecting the Flask application to the RDS database.
10. Configuring Nginx as a reverse proxy.
11. Configuring the Flask application to run through systemd.
12. Deploying and testing the frontend dashboard.

9. Current Architecture Notes

The application currently uses direct access to the Web EC2 instance through its public IP address.

An Application Load Balancer and NAT Gateway are not currently deployed. The application tier is also running in a public subnet at this stage.

These are identified as possible improvements for a future production-oriented implementation.

10. Conclusion

The project demonstrates the deployment and integration of a web application using AWS EC2, Nginx, Python Flask, Amazon RDS, VPC networking, and security groups.