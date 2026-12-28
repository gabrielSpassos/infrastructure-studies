# Local Domain Names POC

## POC Overview

This proof of concept demonstrates how multiple local domain names can route to different instances of one Python application running on a single Linux computer. Local name resolution maps both names to the computer, and Nginx routes requests to the matching Python port based on the hostname.

```mermaid
flowchart LR
    Browser[Web browser]
    Hosts[Local name resolution<br/>/etc/hosts]
    Proxy[Nginx reverse proxy<br/>127.0.0.1:80]
    App1[Python app.py<br/>127.0.0.1:5001]
    App2[Python app.py<br/>127.0.0.1:5002]

    Browser -->|app1.test| Hosts
    Browser -->|app2.test| Hosts
    Hosts -->|Both names resolve to 127.0.0.1| Proxy
    Proxy -->|Host: app1.test| App1
    Proxy -->|Host: app2.test| App2
```

The browser requests `app1.test` or `app2.test`. The Linux computer resolves both names to `127.0.0.1`. Nginx receives the HTTP request and checks its hostname: `app1.test` goes to the Python server on port `5001`, while `app2.test` goes to port `5002`. Both server instances run the same Python code and report their port in the response.

## What Are Domain Names?

A domain name is a human-readable name used to locate a service on a network. For example, a browser can request `app1.test` instead of requiring the user to remember an IP address such as `127.0.0.1`.

When a user enters a domain name, the computer looks up the name through a name resolution system, commonly DNS, to find an IP address. The browser then connects to that address and sends an HTTP request. The request includes the hostname, which lets a web server or reverse proxy host multiple sites on the same IP address and route each request to the correct application.

For this POC, `.test` names are used locally. They are intended for testing and do not need to be registered as public domains. The `/etc/hosts` file provides the local name-to-IP mapping, so this setup does not require a DNS server.

## Components

- **`/etc/hosts`:** maps `app1.test` and `app2.test` to `127.0.0.1`.
- **Nginx:** listens on port `80` and routes requests by hostname.
- **`app.py`:** one Python script runs on ports `5001` and `5002`.
- **`start-servers.sh`:** starts both Python server instances.

## Configure Local Names

Add this line to `/etc/hosts`:

```text
127.0.0.1 app1.test app2.test
```

## Configure Nginx

Install Nginx if it is not already installed. For Debian or Ubuntu:

```bash
sudo apt update
sudo apt install nginx
```

Copy the repository configuration into Nginx's `conf.d` directory, test it, and reload Nginx:

```bash
sudo cp nginx/domain-names-poc.conf /etc/nginx/conf.d/domain-names-poc.conf
sudo nginx -t
sudo systemctl reload nginx
```

Stop Nginx:
```bash
sudo systemctl stop nginx
```

The configuration creates two virtual hosts:

- `app1.test` proxies requests to `127.0.0.1:5001`.
- `app2.test` proxies requests to `127.0.0.1:5002`.

## Start and Use the POC

```bash
./start-servers.sh
```

```bash
curl http://app1.test
curl http://app2.test
```
