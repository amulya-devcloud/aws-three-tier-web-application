<h1 align="center">☁️ AWS Three-Tier Web Application</h1>
<p align="center">
  <strong>Cloud Infrastructure | Web Hosting | Backend Development | Database Integration</strong>
</p>
<p align="center">
  AWS &nbsp;•&nbsp; EC2 &nbsp;•&nbsp; VPC &nbsp;•&nbsp; RDS &nbsp;•&nbsp; Python &nbsp;•&nbsp; Flask &nbsp;•&nbsp; Nginx
</p>
<hr>
<h2>1. Project Overview</h2>
<p>This project demonstrates the deployment of a three-tier web application using Amazon Web Services (AWS).</p>
<p>The application consists of three main components:</p>
<ul>
  <li><strong>Web Tier:</strong> Hosts the frontend and handles incoming HTTP requests using Nginx.</li>
  <li><strong>Application Tier:</strong> Processes backend requests using Python Flask.</li>
  <li><strong>Database Tier:</strong> Stores application data using Amazon RDS MySQL.</li>
</ul>
<p>The project focuses on AWS infrastructure configuration, server administration, application deployment, database connectivity, and security.</p>
<hr>
<h2>2. Architecture Diagram</h2>
<p>The following diagram illustrates the application architecture and communication between its components.</p>
<p align="center">
  <img src="diagrams/architecture.svg" alt="AWS Three-Tier Architecture" width="850">
</p>
<hr>
<h2>3. AWS Infrastructure Configuration</h2>
<h3>3.1 AWS Environment</h3>
<table>
  <thead>
    <tr><th>Parameter</th><th>Configuration</th></tr>
  </thead>
  <tbody>
    <tr><td>Cloud Provider</td><td>Amazon Web Services</td></tr>
    <tr><td>AWS Region</td><td>Asia Pacific (Sydney)</td></tr>
    <tr><td>Region Code</td><td><code>ap-southeast-2</code></td></tr>
    <tr><td>VPC Name</td><td>Three-Tier-Project-VPC</td></tr>
    <tr><td>VPC CIDR</td><td><code>10.1.0.0/16</code></td></tr>
    <tr><td>Operating System</td><td>Amazon Linux 2023</td></tr>
  </tbody>
</table>
<h3>3.2 VPC Subnet Configuration</h3>
<table>
  <thead>
    <tr><th>Subnet Name</th><th>CIDR Block</th><th>Availability Zone</th></tr>
  </thead>
  <tbody>
    <tr><td>Public Subnet</td><td><code>10.1.1.0/24</code></td><td>ap-southeast-2a</td></tr>
    <tr><td>Private App Subnet</td><td><code>10.1.2.0/24</code></td><td>ap-southeast-2a</td></tr>
    <tr><td>Private DB Subnet</td><td><code>10.1.3.0/24</code></td><td>ap-southeast-2a</td></tr>
    <tr><td>Private DB Subnet 2</td><td><code>10.1.4.0/24</code></td><td>ap-southeast-2b</td></tr>
    <tr><td>Private Web Subnet</td><td><code>10.1.5.0/24</code></td><td>ap-southeast-2a</td></tr>
    <tr><td>Public Subnet 2</td><td><code>10.1.6.0/24</code></td><td>ap-southeast-2b</td></tr>
  </tbody>
</table>
<p><strong>Deployment note:</strong> The Web EC2 instance is deployed in Public Subnet, and the Application EC2 instance is deployed in Public Subnet 2. The RDS database is configured as non-publicly accessible.</p>
<h3>3.3 Compute and Database Resources</h3>
<table>
  <thead>
    <tr><th>Resource</th><th>Details</th></tr>
  </thead>
  <tbody>
    <tr><td>Web Server</td><td>Amazon EC2</td></tr>
    <tr><td>Web Server Private IP</td><td><code>10.1.1.156</code></td></tr>
    <tr><td>Application Server</td><td>Amazon EC2</td></tr>
    <tr><td>Application Server Private IP</td><td><code>10.1.6.155</code></td></tr>
    <tr><td>Database Service</td><td>Amazon RDS</td></tr>
    <tr><td>Database Engine</td><td>MySQL</td></tr>
    <tr><td>Database Name</td><td><code>threetierdb</code></td></tr>
    <tr><td>Database Port</td><td><code>3306</code></td></tr>
  </tbody>
</table>
<hr>
<h2>4. Technology Stack</h2>
<table>
  <thead>
    <tr><th>Category</th><th>Technology</th><th>Purpose</th></tr>
  </thead>
  <tbody>
    <tr><td>Cloud Platform</td><td>AWS</td><td>Cloud infrastructure</td></tr>
    <tr><td>Networking</td><td>Amazon VPC</td><td>Network configuration</td></tr>
    <tr><td>Compute</td><td>Amazon EC2</td><td>Virtual server hosting</td></tr>
    <tr><td>Database Service</td><td>Amazon RDS</td><td>Managed database hosting</td></tr>
    <tr><td>Database</td><td>MySQL</td><td>Data storage</td></tr>
    <tr><td>Operating System</td><td>Amazon Linux 2023</td><td>Server operating system</td></tr>
    <tr><td>Web Server</td><td>Nginx</td><td>Web hosting and reverse proxy</td></tr>
    <tr><td>Programming Language</td><td>Python</td><td>Backend development</td></tr>
    <tr><td>Framework</td><td>Flask</td><td>API development</td></tr>
    <tr><td>Frontend</td><td>HTML</td><td>User interface</td></tr>
    <tr><td>Version Control</td><td>Git and GitHub</td><td>Source code management</td></tr>
  </tbody>
</table>
<hr>
<h2>5. Security Configuration</h2>
<p>AWS Security Groups were configured to control communication between the application components.</p>
<h3>5.1 Security Group Rules</h3>
<table>
  <thead>
    <tr><th>Security Group</th><th>Port</th><th>Protocol</th><th>Purpose</th></tr>
  </thead>
  <tbody>
    <tr><td>ALB Security Group</td><td>80</td><td>TCP</td><td>Intended HTTP access for a future load balancer</td></tr>
    <tr><td>Web Server Security Group</td><td>22</td><td>TCP</td><td>SSH administration</td></tr>
    <tr><td>Web Server Security Group</td><td>80</td><td>TCP</td><td>HTTP access</td></tr>
    <tr><td>App Server Security Group</td><td>22</td><td>TCP</td><td>SSH administration</td></tr>
    <tr><td>App Server Security Group</td><td>5000</td><td>TCP</td><td>Flask backend communication</td></tr>
    <tr><td>Database Security Group</td><td>3306</td><td>TCP</td><td>MySQL database access</td></tr>
  </tbody>
</table>
<p><em>Note: An Application Load Balancer is not currently deployed. It is planned as a future enhancement.</em></p>
<h3>5.2 Security Practices</h3>
<ul>
  <li>Restricted SSH access to the configured administrator IP.</li>
  <li>Configured database access through the application server security group.</li>
  <li>Kept the RDS database non-publicly accessible.</li>
  <li>Stored database credentials outside the public GitHub repository.</li>
  <li>Configured security group rules for application communication.</li>
</ul>
<hr>
<h2>6. Application Implementation</h2>
<h3>6.1 Web Tier</h3>
<ul>
  <li>Launched an EC2 instance using Amazon Linux 2023.</li>
  <li>Installed and configured Nginx.</li>
  <li>Created the frontend dashboard using HTML.</li>
  <li>Configured Nginx as a reverse proxy.</li>
  <li>Forwarded backend requests to the Flask application.</li>
</ul>
<h3>6.2 Application Tier</h3>
<ul>
  <li>Launched a separate EC2 instance.</li>
  <li>Developed the backend application using Python Flask.</li>
  <li>Implemented API endpoints.</li>
  <li>Configured connectivity with the MySQL database.</li>
  <li>Created a systemd service to manage the Flask application.</li>
  <li>Verified automatic service recovery after process failure.</li>
</ul>
<h3>6.3 Database Tier</h3>
<ul>
  <li>Created an Amazon RDS MySQL instance.</li>
  <li>Configured a DB subnet group.</li>
  <li>Created the <code>threetierdb</code> database.</li>
  <li>Configured database connectivity through security groups.</li>
  <li>Kept the database inaccessible from the public internet.</li>
</ul>
<hr>
<h2>7. Backend API Endpoints</h2>
<p>The Flask backend provides the following endpoints:</p>
<table>
  <thead>
    <tr><th>HTTP Method</th><th>Endpoint</th><th>Description</th></tr>
  </thead>
  <tbody>
    <tr><td>GET</td><td><code>/</code></td><td>Application dashboard</td></tr>
    <tr><td>GET</td><td><code>/health</code></td><td>Application health check</td></tr>
    <tr><td>GET</td><td><code>/users</code></td><td>Retrieve user records</td></tr>
    <tr><td>POST</td><td><code>/users</code></td><td>Register a user</td></tr>
  </tbody>
</table>
<hr>
<h2>8. Project Screenshots</h2>
<p>The following screenshots document the AWS infrastructure and application deployment.</p>
<h3>8.1 Application Dashboard</h3>
<p align="center">
  <img src="screenshots/application-dashboard.PNG" alt="Application Dashboard" width="800">
</p>
<h3>8.2 VPC Configuration</h3>
<p align="center">
  <img src="screenshots/vpc-configuration.PNG" alt="VPC Configuration" width="800">
</p>
<h3>8.3 EC2 Instances</h3>
<p align="center">
  <img src="screenshots/ec2-instances.PNG" alt="EC2 Instances" width="800">
</p>
<h3>8.4 RDS Database</h3>
<p align="center">
  <img src="screenshots/rds-database.PNG" alt="RDS Database" width="800">
</p>
<h3>8.5 Web Server Security Group</h3>
<p align="center">
  <img src="screenshots/web-security-group.PNG" alt="Web Server Security Group" width="800">
</p>
<h3>8.6 Application Server Security Group</h3>
<p align="center">
  <img src="screenshots/app-security-group.PNG" alt="Application Server Security Group" width="800">
</p>
<h3>8.7 Application Health Check</h3>
<p align="center">
  <img src="screenshots/application-health-check.PNG" alt="Application Health Check" width="800">
</p>
<hr>
<h2>9. Testing and Validation</h2>
<table>
  <thead>
    <tr><th>Test Case</th><th>Validation</th></tr>
  </thead>
  <tbody>
    <tr><td>Web dashboard accessibility</td><td>Verified</td></tr>
    <tr><td>Backend health endpoint</td><td>Verified</td></tr>
    <tr><td>Nginx reverse proxy</td><td>Verified</td></tr>
    <tr><td>Flask application service</td><td>Verified</td></tr>
    <tr><td>Automatic service recovery</td><td>Verified</td></tr>
    <tr><td>Valid email validation</td><td>Verified</td></tr>
    <tr><td>Invalid email validation</td><td>Verified</td></tr>
    <tr><td>Database connectivity</td><td>Tested</td></tr>
  </tbody>
</table>
<hr>
<h2>10. Repository Structure</h2>
<p>The project files are organized as follows:</p>
<pre>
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
</pre>
<hr>
<h2>11. Future Enhancements</h2>
<ul>
  <li>Configure an Application Load Balancer.</li>
  <li>Move the application server into a private subnet.</li>
  <li>Configure controlled outbound internet access.</li>
  <li>Implement Auto Scaling.</li>
  <li>Integrate Amazon CloudWatch monitoring.</li>
  <li>Configure HTTPS using SSL/TLS.</li>
  <li>Explore automated deployment.</li>
</ul>
<hr>
<h2>12. Key Learning Outcomes</h2>
<p>Through this hands-on project, I gained practical experience in:</p>
<ul>
  <li>AWS cloud infrastructure deployment.</li>
  <li>VPC and subnet configuration.</li>
  <li>EC2 provisioning and Linux administration.</li>
  <li>Nginx configuration and reverse proxy implementation.</li>
  <li>Python Flask backend development.</li>
  <li>Amazon RDS and MySQL integration.</li>
  <li>AWS Security Group configuration.</li>
  <li>Application testing and troubleshooting.</li>
</ul>
<hr>
<h2>13. Project Status</h2>
<p><strong>Core application deployment and integration completed.</strong></p>
<p><strong>Future scope:</strong> Load balancing, private application networking, monitoring, and automation.</p>
<p align="center">
  <strong>Built as a hands-on AWS Cloud Infrastructure project.</strong>
  <br>
  <em>Learning by building. Improving through practice.</em>
</p>
