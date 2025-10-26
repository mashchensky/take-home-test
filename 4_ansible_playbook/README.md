# Ansible Infrastructure Automation – Ubuntu & RedHat Fleet

This project automates the setup and maintenance of a mixed fleet of **Ubuntu** and **RedHat** Linux servers using **Ansible roles**.

---

## Overview

The automation performs the following tasks across all servers:

### Common (All Servers)
- Gathers system facts  
- Updates package repositories  
- Upgrades all packages  

### Ubuntu Nodes
- Installs and configures **Apache2** web server  
- Serves a static HTML page (`Hello World`) on port **80**  
- Enables the site configuration and disables the default one  
- Restarts Apache automatically on configuration changes  
- Enables Apache to start at boot  

### RedHat Nodes
- Installs **MariaDB Server**  
- Enables and starts the MariaDB service at boot  

---

## Project Structure
```
ansible/
├── playbook.yml           # Main playbook orchestrating all roles
├── inventory.ini          # Host inventory (Ubuntu & RedHat nodes)
├── ansible.cfg            # Global Ansible configuration
└── roles/
    ├── common/            # Common update/upgrade logic
    │   └── tasks/main.yml
    ├── webserver/         # Apache setup for Ubuntu
    │   ├── tasks/main.yml
    │   ├── templates/hello.conf.j2
    │   └── files/index.html
    └── database/          # MariaDB setup for RedHat
        └── tasks/main.yml
```