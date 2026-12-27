Testing and Validation

1. Overview

Testing was performed to verify that the three-tier web application works correctly and that communication between the frontend, backend, and database is successful.

2. Frontend Testing

Component: HTML, CSS and JavaScript dashboard
Hosted on: Nginx Web Server
Access: HTTP through the Web EC2 public IP

Tests performed:

* Verified that the dashboard loads in a browser.
* Verified that the user registration form is displayed.
* Checked required field validation.
* Checked email format validation.
* Verified that the registered users are displayed on the dashboard.

Result: Frontend dashboard loaded successfully.

3. Backend API Testing

Component: Python Flask application
Hosted on: Application EC2
Port: 5000

Endpoint	Test	Expected result
/	Application status	Running message
/health	Health check	Healthy status
/users GET	Retrieve users	User records returned
/users POST	Register user	User added successfully

Result: The Flask application responded to the tested requests.

4. Input Validation Testing

The registration form was tested with valid and invalid email addresses.

Test Input	Expected Result	Observed Result
a@b	Reject invalid email	Rejected
test@gmail.com	Accept valid email	Accepted

Validation is implemented in both the frontend and backend.

Result: Email validation worked as expected for the tested inputs.

5. Database Testing

Database: Amazon RDS for MySQL
Database Name: threetierdb

Tests performed:

* Verified the application database connection.
* Verified that the users table is created.
* Tested inserting a user record.
* Tested retrieving user records through the API.

Result: Database operations were successful during application testing.

6. Web Server and Reverse Proxy Testing

Web Server: Nginx

Tests performed:

* Verified that Nginx serves the dashboard.
* Verified that API requests are forwarded to the Flask application server.
* Verified communication using the application server’s private IP address and port 5000.

Result: Nginx successfully served the frontend and forwarded API requests.

7. Application Service Testing

The Flask application was configured as a systemd service.

Tests performed:

* Checked the service status.
* Restarted the application service.
* Tested automatic restart after the application process was terminated.

Result: The application service restarted automatically during testing.

8. Security Testing

The following security configurations were reviewed:

* SSH access restricted to the configured administrator IP.
* Application port 5000 restricted to the Web Server security group.
* Database port 3306 restricted to the Application Server security group.
* Amazon RDS configured as not publicly accessible.

Result: The configured security group rules support the intended communication between tiers.

9. Conclusion

The application was tested across its frontend, backend, database, web server, and service-management components. The tested registration, email validation, database operations, and application service restart behaved as expected.