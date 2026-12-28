# Local Domain Names POC

## POC Overview

This proof of concept demonstrates how multiple domain names can route to different instances of one Python application running on a single Linux computer. It uses local name resolution, an Nginx reverse proxy, and one Python HTTP server script started on two ports.

```mermaid
flowchart LR
    Browser[Web browser]
    Hosts[Local name resolution<br/>/etc/hosts or dnsmasq]
    Proxy[Nginx reverse proxy<br/>127.0.0.1:80]
    App1[Python app.py<br/>127.0.0.1:5001]
    App2[Python app.py<br/>127.0.0.1:5002]

    Browser -->|app1.test| Hosts
    Browser -->|app2.test| Hosts
    Hosts -->|Both names resolve to 127.0.0.1| Proxy
    Proxy -->|Host: app1.test| App1
    Proxy -->|Host: app2.test| App2
```

The browser requests `app1.test` or `app2.test`. Local name resolution maps both names to the same computer (`127.0.0.1`). Nginx receives the HTTP request and checks its hostname to decide which server instance should handle it. Both instances use the same Python code, but listen on different ports and report their port in the response.

## What Are Domain Names?

A domain name is a human-readable name used to locate a service on a network. For example, a browser can request `app1.test` instead of requiring the user to remember an IP address such as `127.0.0.1`.

When a user enters a domain name, the computer looks up the name through a name resolution system, commonly DNS, to find an IP address. The browser then connects to that address and sends an HTTP request. The request includes the hostname, which lets a web server or reverse proxy host multiple sites on the same IP address and route each request to the correct application.

## Planned Components

- **Local name resolution:** maps `app1.test` and `app2.test` to `127.0.0.1`.
- **Nginx:** receives requests and routes them based on the requested hostname.
- **Python server:** one `app.py` script runs on ports `5001` and `5002` and reports its listening port.

## Expected Result

After local name resolution and Nginx are configured, opening `http://app1.test` and `http://app2.test` in a browser should show responses identifying ports `5001` and `5002`, respectively. Both domain names resolve to the same Linux computer.

## Run the Python Servers

The project uses only the Python standard library. Start both server instances with:

```bash
./start-servers.sh
```

The script starts `app.py` on ports `5001` and `5002`. In another terminal, check the responses:

```bash
curl http://127.0.0.1:5001
curl http://127.0.0.1:5002
```

Each response includes the port of the server that handled the request. Press `Ctrl+C` in the first terminal to stop both instances.