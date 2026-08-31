# ☁️ Cloud Flask Application — AWS Production Deployment

A production-style Flask web application deployed on **AWS EC2**, using **MySQL, Gunicorn, systemd, Nginx, GoDaddy DNS, and HTTPS**.

The project demonstrates a complete cloud deployment workflow from application development to production hosting, including secure authentication and role-based admin access.

---

## 📌 Project Overview

This project is a Python Flask web application deployed on an Ubuntu-based AWS EC2 instance.

It includes:

- 👤 User registration and login
- 🔐 Secure password hashing
- 🔄 Password change/reset functionality
- 👨‍💼 Admin authentication
- 🛡️ Role-based access control
- 📊 Admin dashboard
- 👥 Registered-user management view
- 🗄️ MySQL database integration
- 🦄 Gunicorn production WSGI server
- ⚙️ systemd service management
- 🌐 Nginx reverse proxy
- 🌍 Custom DNS subdomain
- 🔒 HTTPS/SSL with Let's Encrypt
- 🚀 Production-style deployment on AWS EC2

---

## 🏗️ Architecture

```text
                         🌍 Internet
                              │
                              ▼
                 cloud.codinghaveli.com
                              │
                         HTTPS :443
                              │
                              ▼
                    ┌─────────────────┐
                    │      Nginx      │
                    │ Reverse Proxy   │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    Gunicorn     │
                    │   127.0.0.1:8000│
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Flask Application│
                    │                 │
                    │ Authentication  │
                    │ Admin Portal    │
                    │ Business Logic │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │      MySQL      │
                    │  cloud_test_db  │
                    └─────────────────┘
```

### Service Responsibilities

| Component | Purpose |
|---|---|
| AWS EC2 | Hosts the application |
| Ubuntu | Server operating system |
| Flask | Python web application framework |
| PyMySQL | Python-to-MySQL connectivity |
| MySQL | Persistent application database |
| Gunicorn | Production WSGI application server |
| systemd | Runs and manages Gunicorn as a Linux service |
| Nginx | Web server and reverse proxy |
| GoDaddy DNS | DNS management for the custom domain |
| Let's Encrypt | SSL/TLS certificate |
| Git/GitHub | Source-code version control |

---

## 🛠️ Technology Stack

### Backend

- Python 3
- Flask
- PyMySQL
- Werkzeug password hashing
- python-dotenv

### Database

- MySQL
- Database: `cloud_test_db`

### Cloud / DevOps

- AWS EC2
- Ubuntu Linux
- Gunicorn
- systemd
- Nginx
- DNS
- HTTPS / SSL
- Git
- GitHub

### Frontend

- HTML5
- CSS3
- Jinja2 templates
- Responsive CSS

---

## ✨ Application Features

### 👤 User Authentication

Users can:

- Register an account
- Login securely
- Access a protected dashboard
- Change their password
- Logout

Passwords are stored as secure password hashes rather than plaintext passwords.

### 👨‍💼 Admin Portal

Administrators have a separate authentication flow:

```text
/admin/login
       ↓
/admin/dashboard
```

The admin dashboard provides:

- Total user count
- Total admin count
- Registered-user list
- User roles
- Account creation information

### 🛡️ Role-Based Authorization

Normal users cannot access:

```text
/admin/dashboard
```

The server checks the user's session and role before allowing access.

---

## 🌐 Application URLs

Production application:

```text
https://cloud.codinghaveli.com
```

Main routes:

```text
/                       → Application entry point
/login                  → User login
/register               → User registration
/dashboard              → Protected user dashboard
/reset-password         → Password change
/logout                 → Logout

/admin/login            → Admin login
/admin/dashboard        → Protected admin dashboard
```

> Protected routes require the appropriate authenticated session.

---

## 🗄️ Database

The application uses MySQL with a database named:

```text
cloud_test_db
```

The primary user table contains information such as:

```text
users
├── id
├── username
├── email
├── password_hash
├── role
└── created_at
```

Example roles:

```text
user
admin
```

### Database Security

The application uses a dedicated database user rather than connecting as MySQL `root`.

Database credentials are stored in an environment file:

```text
.env
```

The `.env` file is intentionally excluded from Git:

```text
.env
```

---

## 🔐 Security

Security practices implemented in this project include:

- Password hashing
- Session-based authentication
- Server-side authorization
- Separate admin authentication
- Environment variables for secrets
- Nginx reverse proxy
- HTTPS/SSL
- Gunicorn bound to localhost
- MySQL not publicly exposed
- `.env` excluded from Git
- Virtual environment excluded from Git

### Recommended AWS Security Group

```text
22   → SSH
80   → HTTP
443  → HTTPS
```

Application/database development ports should not be publicly exposed:

```text
5000  ❌
8000  ❌
3306  ❌
```

Gunicorn listens internally on:

```text
127.0.0.1:8000
```

---

## ☁️ AWS EC2 Deployment

The application is hosted on an Ubuntu EC2 instance.

Basic deployment flow:

```text
AWS EC2
   ↓
Ubuntu
   ↓
Python + Virtual Environment
   ↓
Flask Application
   ↓
Gunicorn
   ↓
systemd
   ↓
Nginx
   ↓
HTTPS
```

### EC2 Setup

Connect to the server through SSH:

```bash
ssh -i "your-key.pem" ubuntu@YOUR_EC2_IP
```

Navigate to the project:

```bash
cd ~/cloud-project
```

---

## 🐍 Python Environment

Create/activate the virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 📦 Requirements

The project dependencies are stored in:

```text
requirements.txt
```

Generate/update the file with:

```bash
pip freeze > requirements.txt
```

---

## 🦄 Gunicorn

Flask's development server is not intended for production.

Gunicorn is used as the production WSGI server.

Manual test:

```bash
gunicorn --bind 127.0.0.1:8000 app:app
```

The command means:

```text
app.py
  ↓
Flask object: app
  ↓
Gunicorn
  ↓
127.0.0.1:8000
```

---

## ⚙️ systemd

Gunicorn is managed as a Linux service.

Service:

```text
cloud-project.service
```

Useful commands:

```bash
sudo systemctl start cloud-project
```

```bash
sudo systemctl stop cloud-project
```

```bash
sudo systemctl restart cloud-project
```

```bash
sudo systemctl status cloud-project
```

Enable automatic startup:

```bash
sudo systemctl enable cloud-project
```

This allows the application to automatically start after an EC2/Ubuntu reboot.

---

## 🌐 Nginx

Nginx is used as a reverse proxy.

Traffic flow:

```text
Browser
   ↓
Nginx :443
   ↓
Gunicorn :8000
   ↓
Flask
```

Nginx configuration:

```text
/etc/nginx/sites-available/cloud-project
```

Enabled configuration:

```text
/etc/nginx/sites-enabled/cloud-project
```

Test the configuration:

```bash
sudo nginx -t
```

Reload:

```bash
sudo systemctl reload nginx
```

Check status:

```bash
sudo systemctl status nginx
```

---

## 🌍 DNS Configuration

The domain is managed through GoDaddy.

The application uses the subdomain:

```text
cloud.codinghaveli.com
```

DNS configuration:

```text
Type:  A
Name:  cloud
Value: EC2 Elastic IP
```

DNS verification:

```bash
nslookup cloud.codinghaveli.com
```

The subdomain should resolve to the EC2 Elastic IP.

---

## 🔒 HTTPS / SSL

HTTPS is enabled using Let's Encrypt and Certbot.

Certificate management:

```bash
sudo certbot certificates
```

The application is served securely through:

```text
https://cloud.codinghaveli.com
```

HTTP traffic is configured to redirect to HTTPS.

Test:

```bash
curl -I http://cloud.codinghaveli.com
```

and:

```bash
curl -I https://cloud.codinghaveli.com
```

---

## 🧪 Testing

The application was tested at multiple levels.

### Application

```text
Registration       ✅
Login              ✅
Dashboard          ✅
Password change    ✅
Logout             ✅
Admin login        ✅
Admin dashboard    ✅
Role protection    ✅
```

### Infrastructure

```text
EC2                 ✅
MySQL               ✅
Gunicorn            ✅
systemd             ✅
Nginx               ✅
DNS                 ✅
HTTPS               ✅
```

### Service Checks

```bash
sudo systemctl status mysql
sudo systemctl status cloud-project
sudo systemctl status nginx
```

All required services should be:

```text
Active: active (running)
```

---

## 📸 Screenshots

Add screenshots to this section as the project is documented.

Recommended screenshots:

```text
docs/
├── login.png
├── register.png
├── dashboard.png
├── admin-login.png
├── admin-dashboard.png
├── ec2.png
├── nginx.png
└── https.png
```

Example Markdown:

```markdown
![Login Page](docs/login.png)
```

```markdown
![Admin Dashboard](docs/admin-dashboard.png)
```

---

## 🚀 Deployment Workflow

The overall deployment process used for this project:

```text
1. Create AWS EC2 instance
        ↓
2. Connect through SSH
        ↓
3. Configure Ubuntu
        ↓
4. Install Python and MySQL
        ↓
5. Create MySQL database/user
        ↓
6. Build Flask application
        ↓
7. Configure .env
        ↓
8. Test Flask locally
        ↓
9. Install Gunicorn
        ↓
10. Create systemd service
        ↓
11. Install Nginx
        ↓
12. Configure reverse proxy
        ↓
13. Configure GoDaddy DNS
        ↓
14. Associate EC2 Elastic IP
        ↓
15. Configure HTTPS with Certbot
        ↓
16. Perform security testing
        ↓
17. Push source code to GitHub
```

---

## 🔧 Troubleshooting

### Check Flask/Gunicorn logs

```bash
sudo journalctl -u cloud-project -n 50 --no-pager
```

Follow logs:

```bash
sudo journalctl -u cloud-project -f
```

### Check Nginx errors

```bash
sudo tail -50 /var/log/nginx/error.log
```

### Check Nginx configuration

```bash
sudo nginx -t
```

### Restart application

```bash
sudo systemctl restart cloud-project
```

### Restart Nginx

```bash
sudo systemctl restart nginx
```

### Check MySQL

```bash
sudo systemctl status mysql
```

---

## 📁 Project Structure

```text
cloud-project/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── reset_password.html
│   ├── admin_login.html
│   └── admin_dashboard.html
│
├── static/
│   └── style.css
│
└── .env                  # Not committed to Git
```

---

## 🔒 Git Security

The following files are intentionally excluded from Git:

```text
.env
venv/
__pycache__/
*.pyc
```

`.env` must never contain credentials that are committed to a public repository.

Before committing:

```bash
git status
```

Verify that `.env` is not listed.

Check:

```bash
git check-ignore .env
```

---

## 🐙 GitHub

Repository:

```text
https://github.com/krushna1448/cloud-flask-project
```

Basic Git workflow:

```bash
git add .
git commit -m "Update application"
git push origin main
```

The repository contains the application source code and deployment-related configuration, while sensitive environment variables remain outside Git.

---

## 🔮 Future Improvements

Possible next improvements include:

- 👤 User profile management
- 📧 Email-based password reset
- 🧑‍💼 Advanced admin user management
- 🗑️ Delete/deactivate users from admin dashboard
- 📊 More admin analytics
- 📝 Application audit logs
- 🐳 Docker containerization
- ☁️ AWS RDS instead of local MySQL
- ⚖️ AWS Application Load Balancer
- 📈 Auto Scaling
- 🔄 CI/CD with GitHub Actions
- 🔐 AWS Secrets Manager / Parameter Store
- 📊 CloudWatch monitoring
- 🚨 Application health checks
- 🧪 Automated unit/integration tests

---

## 🎓 Project Learning Outcomes

This project demonstrates practical experience with:

- Linux server administration
- AWS EC2
- SSH
- MySQL database administration
- Python Flask development
- Authentication and authorization
- Password security
- Environment-based configuration
- Production WSGI deployment
- Gunicorn
- systemd
- Nginx reverse proxy
- DNS configuration
- SSL/TLS
- Git/GitHub
- Basic cloud security
- Production troubleshooting

---

## 👨‍💻 Author

**Krushna**

GitHub:

```text
https://github.com/krushna1448
```

Project:

```text
Cloud Flask Application
```

---

## ⭐ Final Architecture Summary

```text
                         USER
                          │
                          ▼
              cloud.codinghaveli.com
                          │
                       HTTPS
                          │
                          ▼
                       NGINX
                    Reverse Proxy
                          │
                          ▼
                      GUNICORN
                          │
                          ▼
                       FLASK
                 ┌────────┴────────┐
                 │                 │
             USER AUTH         ADMIN AUTH
                 │                 │
                 └────────┬────────┘
                          │
                          ▼
                        MYSQL
                          │
                          ▼
                    cloud_test_db
```

---

**Status: Production-style Flask deployment completed successfully. 🚀**
