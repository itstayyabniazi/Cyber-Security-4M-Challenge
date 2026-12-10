# 🛡️ Month 01 — Foundations, Reconnaissance & Web Fundamentals

> **Weeks 1–4 | Days 01–28 | 84 Learning Hours**

**Main Objective:** Refresh previously learned cybersecurity fundamentals, become confident with HTTP and Burp Suite, and develop a structured reconnaissance and enumeration methodology.

This month focuses on strengthening the foundations required for penetration testing and bug bounty hunting.

Rather than repeating beginner courses from scratch, the emphasis will be on revising previously completed HTB modules through practical exercises, identifying knowledge gaps, and developing independent problem-solving skills.

---

# 📌 1. Monthly Overview

| Parameter | Details |
|---|---|
| Duration | 4 Weeks |
| Total Days | 28 Days |
| Daily Study Time | 3 Hours |
| Total Learning Hours | 84 Hours |
| Main Focus | Networking, Linux, Python, Reconnaissance, Web Fundamentals |
| Primary Platforms | HTB Academy, LabEx, PortSwigger |
| Supporting Resources | CEH v12, 90DaysOfCyberSecurity, roadmap.sh |

### Learning Objectives

By the end of Month 01, I aim to:

- Refresh networking fundamentals, including TCP/IP, OSI, DNS, HTTP and HTTPS.
- Understand TCP handshakes, ports, protocols, and network communication.
- Become comfortable with Linux commands and filesystem permissions.
- Revise Bash and Python fundamentals.
- Write basic Python scripts for cybersecurity-related tasks.
- Understand Git and GitHub workflows.
- Develop passive and active reconnaissance skills.
- Practice WHOIS, DNS enumeration, subdomain discovery, and OSINT.
- Understand web technology fingerprinting and historical URL discovery.
- Revise Nmap and service enumeration.
- Learn web directory and endpoint discovery using FFUF.
- Become comfortable with Burp Suite Proxy, Repeater, Intruder, Decoder and Comparer.
- Develop a structured reconnaissance and web enumeration methodology.

---

# 🗓️ 2. Weekly Learning Schedule

## Week 01 — Networking & Web Fundamentals

**Days 01–07**

**Objective:** Refresh networking concepts and understand how web applications communicate over HTTP/HTTPS.

You have already completed HTB Network Enumeration with Nmap, Web Requests, and Introduction to Web Applications. We will revise these through exercises rather than repeating the complete beginner modules.

### Daily Schedule

| Day | Study Topic | Practical Task |
|---|---|---|
| 01 | TCP/IP and OSI Models | Draw both models and explain encapsulation. |
| 02 | TCP, UDP, Ports and Protocols | Analyze TCP handshakes in Wireshark. |
| 03 | DNS, HTTP and HTTPS | Inspect DNS queries and HTTP requests. |
| 04 | HTTP Methods, Headers and Status Codes | Inspect GET, POST, PUT, DELETE and response headers. |
| 05 | Cookies, Sessions and Authentication | Examine session cookies and their attributes. |
| 06 | Same-Origin Policy, CORS and TLS | Investigate browser security behavior. |
| 07 | Weekly Revision | Create a networking and HTTP cheat sheet; test yourself without notes. |

### Learning Resources

**HTB Academy**
- Web Requests — Revision.

**CEH v12**
- Module 01: Introduction to Ethical Hacking.
- Section: Information Security Overview.

**90DaysOfCyberSecurity**
- Network+ Days 01–07.

**LabEx**
- Networking exercises.

### Week 01 Expected Outcomes

- Understand the OSI and TCP/IP models.
- Explain TCP handshakes and UDP communication.
- Understand DNS resolution.
- Inspect HTTP requests and responses.
- Understand cookies, sessions and authentication.
- Understand browser security concepts such as CORS and Same-Origin Policy.
- Analyze basic network traffic using Wireshark.

### Week 01 Deliverables

- Networking fundamentals notes.
- OSI and TCP/IP comparison diagram.
- Wireshark packet analysis screenshots.
- HTTP methods and status codes cheat sheet.
- DNS and HTTP practical observations.

**Week Folder:** [`Week-01`](./Week-01/README.md)

---

## Week 02 — Linux, Bash & Python Revision

**Days 08–14**

**Objective:** Strengthen Linux command-line skills, revise programming fundamentals, and develop basic scripting capabilities for cybersecurity tasks.

### Daily Schedule

| Day | Study Topic | Practical Task |
|---|---|---|
| 08 | Linux Filesystem and Permissions | Practice `ls`, `find`, `grep`, `chmod`, `chown`. |
| 09 | Linux Processes and Networking | Practice `ps`, `ss`, `netstat`, `lsof`. |
| 10 | Bash Fundamentals | Write scripts using variables, loops and conditions. |
| 11 | Python Fundamentals | Practice strings, lists, dictionaries and functions. |
| 12 | Python for Security | Parse URLs, files and HTTP responses. |
| 13 | Git and GitHub | Create and organize your cybersecurity learning repository. |
| 14 | Weekly Revision | Write a Python script that reads and organizes a list of URLs. |

### Learning Resources

**HTB Academy**
- Linux Fundamentals — Test yourself first and revisit weak sections.

**90DaysOfCyberSecurity**
- Linux Days 15–28.
- Python Days 29–42.
- Git Days 57–63.

**LabEx**
- Linux labs.
- Python labs.

### Week 02 Expected Outcomes

- Navigate the Linux filesystem confidently.
- Understand Linux permissions and ownership.
- Inspect running processes and network connections.
- Write basic Bash scripts.
- Understand Python data structures and functions.
- Write basic Python scripts for URL processing and file handling.
- Understand Git commits, repositories and GitHub workflows.

### Week 02 Deliverables

- Linux commands cheat sheet.
- Bash practice scripts.
- Python fundamentals notes.
- Python URL organizer script.
- Git and GitHub workflow notes.

**Week Folder:** [`Week-02`](./Week-02/README.md)

---

## Week 03 — Reconnaissance & Information Gathering

**Days 15–21**

<kbd>Important for Bug Bounty Hunting</kbd>

**Objective:** Develop a proper reconnaissance methodology and understand how information about a target can be collected, analyzed and organized.

Reconnaissance is an important part of bug bounty hunting. Before investigating vulnerabilities, you need to understand the target's attack surface.

### Daily Schedule

| Day | Study Topic | Practical Task |
|---|---|---|
| 15 | Passive vs Active Reconnaissance | Identify what information can be collected without directly testing a target. |
| 16 | WHOIS, DNS and Subdomains | Practice `whois`, `dig`, `nslookup`. |
| 17 | Search Engines and OSINT | Practice Google dorking on permitted test subjects. |
| 18 | Certificate Transparency | Explore certificate-based hostname discovery. |
| 19 | Web Technology Fingerprinting | Identify technologies, frameworks and servers. |
| 20 | Web Archives and Historical URLs | Explore archived pages and historical endpoints. |
| 21 | Weekly Revision | Produce a reconnaissance report for a deliberately scoped practice target. |

### Learning Resources

**HTB Academy**
- Information Gathering – Web Edition.

**CEH v12**
- Module 02: Footprinting and Reconnaissance.

**roadmap.sh**
- Reconnaissance branch.
- OSINT branch.

### Suggested Tools

- WHOIS
- `dig`
- `nslookup`
- `crt.sh`
- Browser search operators
- Web archive services
- Technology fingerprinting tools

### Week 03 Expected Outcomes

- Understand passive and active reconnaissance.
- Perform basic DNS and WHOIS investigations.
- Understand certificate transparency.
- Discover and organize hostnames.
- Identify web technologies and frameworks.
- Investigate historical URLs and archived web content.
- Understand the difference between discovered assets and authorized testing scope.

### Week 03 Deliverables

- Reconnaissance methodology notes.
- DNS and WHOIS investigation notes.
- Subdomain discovery results.
- Technology fingerprinting observations.
- Historical URL discovery notes.
- Mini reconnaissance report.

**Week Folder:** [`Week-03`](./Week-03/README.md)

---

## Week 04 — Nmap, Web Enumeration & Burp Suite

**Days 22–28**

**Objective:** Refresh network scanning skills and develop practical experience with web enumeration and HTTP interception using Burp Suite.

This week combines your previously completed HTB modules with additional hands-on exercises.

### Daily Schedule

| Day | Study Topic | Practical Task |
|---|---|---|
| 22 | Nmap Revision | Perform host discovery and port scanning in HTB labs. |
| 23 | Service and Version Enumeration | Investigate services and their exposed information. |
| 24 | Web Directory Discovery | Practice FFUF in a controlled lab. |
| 25 | Burp Suite Proxy | Intercept, inspect and modify HTTP requests. |
| 26 | Burp Repeater and Intruder | Repeat requests and understand parameter behavior. |
| 27 | Burp Decoder and Comparer | Decode data and compare HTTP responses. |
| 28 | Monthly Assessment | Conduct a mini reconnaissance and web enumeration exercise. |

### Learning Resources

**HTB Academy**
- Network Enumeration with Nmap — Revision.
- Using Web Proxies — Revision.
- Attacking Web Applications with Ffuf.

**CEH v12**
- Module 02: Footprinting and Reconnaissance.
- Module 03: Scanning Networks.

### Suggested Tools

- Nmap
- FFUF
- Burp Suite Community Edition
- Browser Developer Tools
- cURL

### Week 04 Expected Outcomes

- Perform network discovery and port scanning.
- Understand service and version enumeration.
- Identify exposed network services.
- Discover web directories and endpoints.
- Intercept and inspect HTTP requests.
- Modify requests using Burp Suite.
- Understand the purpose of Repeater, Intruder, Decoder and Comparer.
- Combine reconnaissance and enumeration into a structured workflow.

### Week 04 Deliverables

- Nmap scanning notes.
- Service enumeration results.
- FFUF practical exercise.
- Burp Suite practical screenshots.
- Mini web enumeration report.

**Week Folder:** [`Week-04`](./Week-04/README.md)

---

# 📚 3. Month 01 Resource Reference

A consolidated reference for all resources used during this month.

| Resource | Relevant Topics | Link |
|---|---|---|
| HTB Academy | Web Requests, Linux Fundamentals, Information Gathering, Nmap, Web Proxies, FFUF | [HTB Academy](https://academy.hackthebox.com/catalogue) |
| CEH v12 | Modules 01, 02 and 03 | Official PDF Handbooks |
| 90DaysOfCyberSecurity | Network+, Linux, Python, Git | [GitHub Repository](https://github.com/farhanashrafdev/90DaysOfCyberSecurity) |
| LabEx | Networking, Linux and Python | [LabEx](https://labex.io/learn/cybersecurity) |
| roadmap.sh | Reconnaissance and OSINT | [Cybersecurity Roadmap](https://roadmap.sh/cyber-security) |

### Previously Completed HTB Modules

The following modules have already been completed and will be used for revision:

- Network Enumeration with Nmap.
- Web Requests.
- Introduction to Web Applications.
- Using Web Proxies.

**Revision Strategy:** Test your knowledge through practical exercises first. Revisit specific sections only when you identify knowledge gaps.

---

# 🛠️ 4. Tools to Practice This Month

| Category | Tools | Purpose |
|---|---|---|
| Network Analysis | Wireshark, tcpdump | Analyze network traffic. |
| Network Investigation | Nmap | Discover hosts, ports and services. |
| DNS Investigation | WHOIS, dig, nslookup | Investigate domains and DNS records. |
| Reconnaissance | crt.sh, web archives | Discover hostnames and historical information. |
| Web Enumeration | FFUF | Discover directories and endpoints. |
| Web Testing | Burp Suite | Intercept and analyze HTTP communication. |
| Programming | Python, Bash | Automate basic tasks. |
| Version Control | Git, GitHub | Maintain notes, scripts and projects. |

---

# 🧪 5. Monthly Practical Project

## Project 01 — Web Reconnaissance & Enumeration Report

**Target Completion:** Day 28

**Objective:** Apply the knowledge acquired during the first month to produce a structured reconnaissance and web enumeration report.

### Project Scope

Create a report documenting the reconnaissance and information-gathering process for a deliberately scoped practice target.

### Required Sections

**1. Target Scope and Authorization**
- Identify the practice target.
- Document the permitted scope.
- Record any testing restrictions.

**2. Domain and Subdomain Inventory**
- Identify the main domain.
- Document discovered subdomains.
- Organize the discovered assets.

**3. DNS Records**
- Identify relevant DNS records.
- Document A, AAAA, MX, NS and TXT records where applicable.

**4. Technology Fingerprinting**
- Identify web servers.
- Identify frameworks and technologies.
- Record relevant HTTP headers.

**5. HTTP Response Observations**
- Examine HTTP status codes.
- Inspect response headers.
- Identify redirects and other interesting behavior.

**6. Discovered Endpoints**
- Document discovered directories.
- Record relevant URLs and endpoints.
- Organize findings for further investigation.

**7. Potential Areas for Further Investigation**
- Identify interesting application functionality.
- Highlight potentially sensitive endpoints without accessing unauthorized data.
- Record questions and hypotheses for future testing.

### Project Folder

`Projects/01-Web-Reconnaissance-Report/`

### Final Deliverables

- Reconnaissance report (Markdown or PDF).
- Relevant screenshots.
- DNS investigation notes.
- Subdomain and endpoint inventory.
- Nmap and FFUF outputs where permitted.
- Key findings and observations.

**Important:** Use an authorized training target or a program explicitly permitting the activities performed. Follow its scope, rules and restrictions.

---

# 📊 6. Monthly Progress Tracker

Use this checklist to track your overall progress throughout Month 01.

### Week 01 — Networking & Web Fundamentals

- [ ] Day 01 — TCP/IP and OSI Models.
- [ ] Day 02 — TCP, UDP, Ports and Protocols.
- [ ] Day 03 — DNS, HTTP and HTTPS.
- [ ] Day 04 — HTTP Methods, Headers and Status Codes.
- [ ] Day 05 — Cookies, Sessions and Authentication.
- [ ] Day 06 — Same-Origin Policy, CORS and TLS.
- [ ] Day 07 — Weekly Revision and Cheat Sheet.

### Week 02 — Linux, Bash & Python

- [ ] Day 08 — Linux Filesystem and Permissions.
- [ ] Day 09 — Linux Processes and Networking.
- [ ] Day 10 — Bash Fundamentals.
- [ ] Day 11 — Python Fundamentals.
- [ ] Day 12 — Python for Security.
- [ ] Day 13 — Git and GitHub.
- [ ] Day 14 — Weekly Revision and Python URL Organizer.

### Week 03 — Reconnaissance

- [ ] Day 15 — Passive vs Active Reconnaissance.
- [ ] Day 16 — WHOIS, DNS and Subdomains.
- [ ] Day 17 — Search Engines and OSINT.
- [ ] Day 18 — Certificate Transparency.
- [ ] Day 19 — Web Technology Fingerprinting.
- [ ] Day 20 — Web Archives and Historical URLs.
- [ ] Day 21 — Weekly Reconnaissance Report.

### Week 04 — Nmap, Enumeration & Burp Suite

- [ ] Day 22 — Nmap Revision.
- [ ] Day 23 — Service and Version Enumeration.
- [ ] Day 24 — Web Directory Discovery.
- [ ] Day 25 — Burp Suite Proxy.
- [ ] Day 26 — Burp Repeater and Intruder.
- [ ] Day 27 — Burp Decoder and Comparer.
- [ ] Day 28 — Monthly Assessment.

### Monthly Completion

- [ ] Complete all four weekly assessments.
- [ ] Revise weak concepts.
- [ ] Complete Project 01 — Web Reconnaissance & Enumeration Report.
- [ ] Organize notes and practical exercises.
- [ ] Review the monthly learning objectives.
- [ ] Prepare for Month 02 — Core Web Application Security.

---

# 📁 7. Folder Structure

The following structure will keep the monthly learning material organized.

```text
Month-01/
│
├── README.md
│
├── Week-01/
│   ├── README.md
│   ├── Notes/
│   ├── Practical/
│   └── Resources/
│
├── Week-02/
│   ├── README.md
│   ├── Notes/
│   ├── Practical/
│   └── Resources/
│
├── Week-03/
│   ├── README.md
│   ├── Notes/
│   ├── Practical/
│   └── Resources/
│
├── Week-04/
│   ├── README.md
│   ├── Notes/
│   ├── Practical/
│   └── Resources/
│
└── Projects/
    └── 01-Web-Reconnaissance-Report/
        ├── README.md
        ├── Evidence/
        ├── Results/
        └── Report.md
```

---

# 🧠 8. Learning Rules

Throughout this month, follow these principles:

1. **Revise, don't repeat:** Previously completed HTB modules should be revised through practical exercises.
2. **Understand before using tools:** Know what a command does before executing it.
3. **Practice daily:** Every learning session should include hands-on work.
4. **Document everything:** Maintain notes, commands, observations and screenshots.
5. **Test yourself:** Attempt weekly assessments without relying on notes.
6. **Identify weak areas:** Spend additional time on concepts you cannot explain independently.
7. **Build methodology:** Learn to approach reconnaissance systematically rather than randomly running tools.
8. **Practice responsibly:** Perform active testing only in authorized environments.

---

# 🚀 9. Month 01 Completion Criteria

Month 01 will be considered successfully completed when I can:

- [ ] Explain networking fundamentals without referring to notes.
- [ ] Analyze basic network traffic in Wireshark.
- [ ] Understand HTTP requests, responses and sessions.
- [ ] Work confidently with Linux commands.
- [ ] Write basic Bash and Python scripts.
- [ ] Use Git and GitHub to manage my work.
- [ ] Perform basic passive reconnaissance.
- [ ] Investigate DNS records and subdomains.
- [ ] Identify web technologies and historical URLs.
- [ ] Perform Nmap scanning and service enumeration.
- [ ] Discover web directories using FFUF in a lab.
- [ ] Intercept and modify requests using Burp Suite.
- [ ] Complete the Web Reconnaissance & Enumeration Report.

---

## 🎯 Final Month 01 Goal

By the end of these 28 days, I should have a refreshed foundation in networking, Linux, Python and web technologies, along with practical experience in reconnaissance, network enumeration and web traffic analysis.

Most importantly, I should be able to approach a web application systematically, understand its exposed attack surface, collect relevant information, and prepare it for deeper security testing.

**Next Phase:** [Month 02 — Core Web Application Security](../Month-02/README.md)

---

> **Learn → Practice → Experiment → Understand → Document → Repeat.**

**Consistency over speed. Practical skills over certificates. Understanding over memorization.**