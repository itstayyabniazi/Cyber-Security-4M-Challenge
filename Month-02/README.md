# 🛡️ Month 02 — Core Web Application Vulnerabilities

> **Weeks 5–8 | Days 29–56 | 84 Learning Hours**

**Main Objective:** Become capable of identifying, testing and explaining common web application vulnerabilities without relying on walkthroughs.

This is the most important month of the four-month cybersecurity learning journey.

During this month, the focus shifts from foundational knowledge and reconnaissance to practical web application security testing.

The primary objective is to understand how vulnerabilities work, identify them in controlled environments, reproduce them independently, evaluate their impact, and document findings professionally.

Previously completed HTB modules and PortSwigger labs will serve as the starting point. Instead of repeating completed exercises, the focus will be on revisiting them independently, strengthening weak areas, and progressing toward more challenging labs.

---

# 📌 1. Monthly Overview

| Parameter | Details |
|---|---|
| Duration | 4 Weeks |
| Total Days | 28 Days |
| Daily Study Time | 3 Hours |
| Total Learning Hours | 84 Hours |
| Main Focus | SQL Injection, XSS, Authentication, Access Control, Web Vulnerabilities |
| Primary Platforms | PortSwigger Web Security Academy, HTB Academy |
| Supporting Resources | CEH v12, Cybersecurity Roadmap |

### Learning Objectives

By the end of Month 02, I aim to:

- Understand SQL injection and its different attack techniques.
- Identify error-based, UNION-based and blind SQL injection vulnerabilities.
- Understand database enumeration and database-specific behavior.
- Understand out-of-band SQL injection.
- Identify reflected, stored and DOM-based XSS.
- Understand browser execution contexts, sources, sinks and encoding.
- Understand authentication mechanisms and common authentication vulnerabilities.
- Identify session management weaknesses.
- Understand horizontal and vertical privilege escalation.
- Identify IDOR and Broken Object Level Authorization vulnerabilities.
- Understand path traversal and file upload vulnerabilities.
- Identify OS command injection vulnerabilities.
- Understand Server-Side Request Forgery (SSRF).
- Understand XML External Entity (XXE) vulnerabilities.
- Understand Cross-Site Request Forgery (CSRF) and clickjacking.
- Complete practical vulnerability labs without relying on walkthroughs.
- Develop professional vulnerability documentation and reporting skills.

---

# 🗓️ 2. Weekly Learning Schedule

## Week 05 — SQL Injection

**Days 29–35**

<kbd>Previously Completed: HTB SQL Injection Fundamentals</kbd>

**Objective:** Develop a strong understanding of SQL injection, its different techniques, database behavior, and practical identification methods.

You have already completed HTB SQL Injection Fundamentals and several PortSwigger SQL injection labs.

Your previous PortSwigger progress indicates that you have solved:

- SQL injection login bypass.
- SQL injection vulnerability allowing retrieval of hidden data.
- SQL injection attack, querying database type and version on Oracle.
- SQL injection attack, querying database type and version on MySQL and Microsoft.
- SQL injection attack, listing database contents on non-Oracle databases.
- SQL injection attack, listing database contents on Oracle.
- SQL injection UNION attack, determining the number of columns returned by the query.
- SQL injection with filter bypass via XML encoding.

**Remaining Lab:**

- Blind SQL injection with out-of-band data exfiltration — Not solved.

The remaining lab will be an important practical exercise during this week.

### Daily Schedule

| Day | Study Topic | Practical Task |
|---|---|---|
| 29 | SQL Fundamentals and Query Structure | Revise SQL statements and database behavior. |
| 30 | SQLi Identification and Error-Based Behavior | Complete relevant PortSwigger introductory labs. |
| 31 | UNION-Based SQLi | Reproduce column and data-type identification in a lab. |
| 32 | Database Enumeration | Practice database-specific SQLi exercises. |
| 33 | Blind SQL Injection | Study boolean-based and time-based behavior. |
| 34 | Out-of-Band SQLi | Attempt the unsolved OOB lab; understand the required interaction. |
| 35 | SQLi Assessment | Complete a mixed set of labs without walkthroughs. |

### Learning Resources

**PortSwigger Web Security Academy**

- [SQL Injection](https://portswigger.net/web-security/sql-injection)

**HTB Academy**

- SQL Injection Fundamentals — Revision.
- SQLMap Essentials.

**CEH v12**

- Module 15: SQL Injection.

### Week 05 Expected Outcomes

- Understand SQL queries and database behavior.
- Recognize common SQL injection entry points.
- Understand error-based SQL injection.
- Identify and exploit UNION-based SQL injection in controlled labs.
- Understand database-specific SQL injection behavior.
- Understand boolean-based and time-based blind SQL injection.
- Understand out-of-band SQL injection and its interaction requirements.
- Understand SQL injection prevention and parameterized queries.

### Week 05 Deliverables

- SQL injection methodology notes.
- SQL query and database behavior cheat sheet.
- SQL injection techniques comparison.
- PortSwigger lab completion evidence.
- Blind SQL injection practical notes.
- SQL injection vulnerability write-up.

**Week Folder:** [`Week-01`](./Week-01/README.md)

---

## Week 06 — Cross-Site Scripting (XSS)

**Days 36–42**

**Objective:** Understand how XSS vulnerabilities occur, identify different execution contexts, and learn how to test and explain XSS vulnerabilities.

This week focuses on reflected, stored and DOM-based XSS, along with browser execution behavior and appropriate security controls.

### Daily Schedule

| Day | Study Topic | Practical Task |
|---|---|---|
| 36 | XSS Fundamentals and Contexts | Identify HTML, attribute and JavaScript contexts. |
| 37 | Reflected XSS | Revisit your solved lab without following the solution. |
| 38 | Stored XSS | Understand persistence, execution context and impact. |
| 39 | DOM-Based XSS | Study sources and sinks; complete your unsolved `location.search` lab. |
| 40 | XSS Filters and Encoding | Explore HTML and JavaScript encoding. |
| 41 | XSS Impact and Prevention | Understand session exposure, actions and output encoding. |
| 42 | Weekly Assessment | Solve mixed XSS labs independently and write findings. |

### Learning Resources

**PortSwigger Web Security Academy**

- [Cross-Site Scripting](https://portswigger.net/web-security/cross-site-scripting)

**HTB Academy**

- Cross-Site Scripting (XSS).

**CEH v12**

- Module 14: Hacking Web Applications.

### Week 06 Expected Outcomes

- Understand reflected, stored and DOM-based XSS.
- Identify HTML, attribute and JavaScript execution contexts.
- Understand how untrusted input reaches browser execution contexts.
- Identify DOM-based XSS sources and sinks.
- Understand browser-side filtering and encoding.
- Understand the security impact of XSS.
- Learn appropriate output encoding and prevention techniques.

### Week 06 Deliverables

- XSS fundamentals notes.
- Reflected vs Stored vs DOM-based XSS comparison.
- Sources and sinks cheat sheet.
- Encoding and execution-context notes.
- PortSwigger lab evidence.
- XSS vulnerability write-up.

**Week Folder:** [`Week-02`](./Week-02/README.md)

---

## Week 07 — Authentication, Authorization & Session Security

**Days 43–49**

<kbd>Important for Real-World Bug Bounty Hunting</kbd>

**Objective:** Understand authentication and authorization mechanisms, investigate session management weaknesses, and identify access-control vulnerabilities.

This week is particularly important because real-world bug bounty findings frequently involve incorrect access controls and authentication logic.

The focus will be on understanding how applications manage users, sessions, permissions and access to resources.

### Daily Schedule

| Day | Study Topic | Practical Task |
|---|---|---|
| 43 | Authentication Fundamentals | Understand login, registration and password reset flows. |
| 44 | Authentication Vulnerabilities | Study weak and flawed authentication mechanisms. |
| 45 | Password Reset Vulnerabilities | Test reset-token and account-recovery logic in labs. |
| 46 | Session Management | Study session fixation, expiration and invalidation. |
| 47 | Access Control Fundamentals | Understand horizontal and vertical privilege escalation. |
| 48 | IDOR / Broken Object Level Authorization | Practice unauthorized object-access scenarios in labs. |
| 49 | Weekly Assessment | Solve authentication and access-control labs. |

### Learning Resources

**PortSwigger Web Security Academy**

- [Authentication](https://portswigger.net/web-security/authentication)
- [Access Control](https://portswigger.net/web-security/access-control)

**HTB Academy**

- Login Brute Forcing — Theory and controlled labs.

**CEH v12**

- Module 11: Session Hijacking.

### Week 07 Expected Outcomes

- Understand authentication workflows.
- Identify common authentication weaknesses.
- Understand password reset and account recovery mechanisms.
- Understand session fixation and session lifecycle management.
- Understand session expiration and invalidation.
- Differentiate authentication from authorization.
- Understand horizontal and vertical privilege escalation.
- Identify IDOR and Broken Object Level Authorization vulnerabilities.
- Understand access-control testing methodology.

### Week 07 Deliverables

- Authentication workflow notes.
- Password reset security checklist.
- Session management notes.
- Authentication vs Authorization comparison.
- Horizontal vs Vertical Privilege Escalation comparison.
- IDOR testing methodology.
- PortSwigger lab evidence.
- Authentication or IDOR vulnerability write-up.

**Week Folder:** [`Week-03`](./Week-03/README.md)

---

## Week 08 — Common Web Application Vulnerabilities

**Days 50–56**

**Objective:** Expand practical web application security knowledge by studying additional vulnerabilities commonly encountered during penetration testing and bug bounty hunting.

This week introduces vulnerabilities involving file handling, server-side functionality, XML processing and browser request behavior.

### Daily Schedule

| Day | Study Topic | Practical Task |
|---|---|---|
| 50 | Path Traversal | Complete introductory and intermediate labs. |
| 51 | File Upload Vulnerabilities | Test validation and file-handling behavior in labs. |
| 52 | OS Command Injection | Learn detection and impact in controlled environments. |
| 53 | Server-Side Request Forgery (SSRF) | Study SSRF and internal resource access. |
| 54 | XML External Entity Injection (XXE) | Understand XML parsers and XXE labs. |
| 55 | CSRF and Clickjacking | Complete introductory PortSwigger labs. |
| 56 | Monthly Assessment | Solve a mixed vulnerability challenge without hints. |

### Learning Resources

**PortSwigger Web Security Academy**

- [Path Traversal](https://portswigger.net/web-security/file-path-traversal)
- [File Upload Vulnerabilities](https://portswigger.net/web-security/file-upload)
- [OS Command Injection](https://portswigger.net/web-security/os-command-injection)
- [SSRF](https://portswigger.net/web-security/ssrf)
- [XXE](https://portswigger.net/web-security/xxe)
- [CSRF](https://portswigger.net/web-security/csrf)
- [Clickjacking](https://portswigger.net/web-security/clickjacking)

**HTB Academy**

- File Inclusion.
- Command Injections.

**CEH v12**

- Module 13: Hacking Web Servers.
- Module 14: Hacking Web Applications.
- Module 15: SQL Injection.

### Week 08 Expected Outcomes

- Understand path traversal vulnerabilities.
- Identify insecure file upload handling.
- Understand OS command injection and its impact.
- Understand SSRF and server-side request behavior.
- Understand XML external entity processing.
- Understand CSRF and clickjacking.
- Recognize common vulnerability patterns in web applications.
- Explain appropriate mitigation techniques.

### Week 08 Deliverables

- Path traversal notes.
- File upload testing checklist.
- Command injection notes.
- SSRF methodology notes.
- XXE fundamentals notes.
- CSRF and clickjacking comparison.
- PortSwigger lab evidence.
- Vulnerability write-ups.

**Week Folder:** [`Week-04`](./Week-04/README.md)

---

# 📚 3. Month 02 Resource Reference

A consolidated reference for all resources used during this month.

| Resource | Relevant Topics | Link |
|---|---|---|
| PortSwigger | SQLi, XSS, Authentication, Access Control, Path Traversal, File Upload, Command Injection, SSRF, XXE, CSRF, Clickjacking | [Web Security Academy](https://portswigger.net/web-security/) |
| HTB Academy | SQL Injection Fundamentals, SQLMap Essentials, XSS, Login Brute Forcing, File Inclusion, Command Injections | [HTB Academy](https://academy.hackthebox.com/catalogue) |
| CEH v12 | Modules 11, 13, 14 and 15 | Official PDF Handbooks |
| roadmap.sh | Web application security and vulnerability concepts | [Cybersecurity Roadmap](https://roadmap.sh/cyber-security) |

### Previously Completed HTB Modules

The following modules will be used for revision:

- SQL Injection Fundamentals.
- Introduction to Web Applications.

### Previously Completed PortSwigger Labs

Based on your previously shared progress screenshots:

**SQL Injection**

- SQL injection vulnerability allowing login bypass.
- SQL injection vulnerability allowing retrieval of hidden data.
- SQL injection attack, querying the database type and version on Oracle.
- SQL injection attack, querying the database type and version on MySQL and Microsoft.
- SQL injection attack, listing the database contents on non-Oracle databases.
- SQL injection attack, listing the database contents on Oracle.
- SQL injection UNION attack, determining the number of columns returned by the query.
- SQL injection with filter bypass via XML encoding.

**Blind SQL Injection**

- Blind SQL injection with out-of-band data exfiltration — Not solved.

**Cross-Site Scripting**

- Reflected XSS into HTML context with nothing encoded — Solved.
- Stored XSS into HTML context with nothing encoded — Solved.
- DOM XSS in `document.write` sink using source `location.search` — Not solved.

**Additional Revision**

- Web Requests.
- Introduction to Web Applications.
- Using Web Proxies.

**Revision Strategy:** Reattempt previously completed labs without viewing solutions. For unsolved labs, first study the underlying concept, then attempt the exercise independently.

---

# 🛠️ 4. Tools to Practice This Month

| Category | Tools | Purpose |
|---|---|---|
| Web Interception | Burp Suite | Inspect and modify HTTP requests and responses. |
| SQL Injection | Burp Suite, SQLMap | Understand and test SQL injection in controlled labs. |
| Browser Testing | Browser Developer Tools | Inspect DOM, JavaScript and browser behavior. |
| Web Testing | PortSwigger Academy Labs | Practice common web vulnerabilities. |
| Programming | Python | Develop basic testing and analysis scripts. |
| HTTP Analysis | cURL, Burp Repeater | Examine application behavior and responses. |
| Documentation | Markdown, Git, GitHub | Maintain vulnerability reports and evidence. |

---

# 🧪 5. Monthly Practical Project

## Project 02 — Web Application Security Portfolio

**Target Completion:** Day 56

**Objective:** Build a collection of practical vulnerability write-ups demonstrating an understanding of common web application vulnerabilities and the ability to identify, reproduce and explain them.

### Project Requirements

Produce at least six concise vulnerability write-ups covering the following categories:

| No. | Vulnerability | Suggested Lab / Practical Focus |
|---|---|---|
| 01 | SQL Injection | Login bypass, hidden data retrieval or UNION-based SQLi. |
| 02 | Reflected or Stored XSS | Identify the execution context and demonstrate the vulnerability. |
| 03 | DOM-Based XSS | Identify the source, sink and data flow. |
| 04 | Authentication or IDOR | Demonstrate an authentication weakness or broken access control. |
| 05 | SSRF or XXE | Explain and reproduce server-side request or XML processing behavior. |
| 06 | File Upload or Path Traversal | Demonstrate insecure file handling or path validation. |

### Required Structure for Each Write-up

Every vulnerability report should contain the following sections:

**1. Vulnerability Overview**

- Vulnerability name.
- Short explanation.
- Vulnerability category.

**2. Lab Environment**

- Platform and lab name.
- Testing environment.
- Relevant configuration or prerequisites.

**3. Reproduction Steps**

- Step-by-step explanation.
- Relevant HTTP requests or observations.
- Evidence of successful reproduction.

**4. Technical Explanation**

- Root cause.
- How the vulnerability works.
- Relevant application behavior.

**5. Impact Assessment**

- What an attacker could potentially achieve.
- Affected functionality or data.
- Security implications.

**6. Remediation**

- Recommended security controls.
- Secure coding practices.
- Relevant mitigation techniques.

**7. Evidence**

- Screenshots.
- HTTP request and response samples.
- Relevant lab observations.

### Project Folder

`Projects/02-Web-Application-Security-Portfolio/`

### Final Deliverables

- Minimum six vulnerability write-ups.
- Relevant PortSwigger and HTB lab evidence.
- Technical explanations of vulnerability behavior.
- Reproduction steps.
- Impact assessments.
- Remediation recommendations.
- Summary of lessons learned.

**Important:** Use PortSwigger Academy, HTB labs or explicitly authorized bug bounty environments. Do not test vulnerabilities against systems without permission.

---

# 📊 6. Monthly Progress Tracker

Use this checklist to track your overall progress throughout Month 02.

### Week 05 — SQL Injection

- [ ] Day 29 — SQL Fundamentals and Query Structure.
- [ ] Day 30 — SQLi Identification and Error-Based Behavior.
- [ ] Day 31 — UNION-Based SQLi.
- [ ] Day 32 — Database Enumeration.
- [ ] Day 33 — Blind SQL Injection.
- [ ] Day 34 — Out-of-Band SQLi.
- [ ] Day 35 — SQLi Assessment.

### Week 06 — Cross-Site Scripting

- [ ] Day 36 — XSS Fundamentals and Contexts.
- [ ] Day 37 — Reflected XSS.
- [ ] Day 38 — Stored XSS.
- [ ] Day 39 — DOM-Based XSS.
- [ ] Day 40 — XSS Filters and Encoding.
- [ ] Day 41 — XSS Impact and Prevention.
- [ ] Day 42 — Weekly XSS Assessment.

### Week 07 — Authentication, Authorization & Session Security

- [ ] Day 43 — Authentication Fundamentals.
- [ ] Day 44 — Authentication Vulnerabilities.
- [ ] Day 45 — Password Reset Vulnerabilities.
- [ ] Day 46 — Session Management.
- [ ] Day 47 — Access Control Fundamentals.
- [ ] Day 48 — IDOR / Broken Object Level Authorization.
- [ ] Day 49 — Authentication and Access-Control Assessment.

### Week 08 — Common Web Application Vulnerabilities

- [ ] Day 50 — Path Traversal.
- [ ] Day 51 — File Upload Vulnerabilities.
- [ ] Day 52 — OS Command Injection.
- [ ] Day 53 — Server-Side Request Forgery.
- [ ] Day 54 — XML External Entity Injection.
- [ ] Day 55 — CSRF and Clickjacking.
- [ ] Day 56 — Monthly Assessment.

### Monthly Completion

- [ ] Complete all four weekly assessments.
- [ ] Reattempt previously solved PortSwigger labs independently.
- [ ] Complete the previously unsolved OOB SQLi lab.
- [ ] Complete the previously unsolved DOM XSS lab.
- [ ] Revise weak concepts.
- [ ] Complete at least six vulnerability write-ups.
- [ ] Organize screenshots and practical evidence.
- [ ] Review the monthly learning objectives.
- [ ] Prepare for Month 03 — Advanced Web Security & Practical Penetration Testing.

---

# 📁 7. Folder Structure

The following structure will keep the monthly learning material organized.

```text
Month-02/
│
├── README.md
│
├── Week-01/
│   ├── README.md
│   ├── Notes/
│   ├── Labs/
│   ├── Evidence/
│   └── Resources/
│
├── Week-02/
│   ├── README.md
│   ├── Notes/
│   ├── Labs/
│   ├── Evidence/
│   └── Resources/
│
├── Week-03/
│   ├── README.md
│   ├── Notes/
│   ├── Labs/
│   ├── Evidence/
│   └── Resources/
│
├── Week-04/
│   ├── README.md
│   ├── Notes/
│   ├── Labs/
│   ├── Evidence/
│   └── Resources/
│
└── Projects/
    └── 02-Web-Application-Security-Portfolio/
        ├── README.md
        │
        ├── 01-SQL-Injection/
        │   ├── Report.md
        │   └── Evidence/
        │
        ├── 02-Cross-Site-Scripting/
        │   ├── Report.md
        │   └── Evidence/
        │
        ├── 03-DOM-Based-XSS/
        │   ├── Report.md
        │   └── Evidence/
        │
        ├── 04-Authentication-or-IDOR/
        │   ├── Report.md
        │   └── Evidence/
        │
        ├── 05-SSRF-or-XXE/
        │   ├── Report.md
        │   └── Evidence/
        │
        └── 06-File-Upload-or-Path-Traversal/
            ├── Report.md
            └── Evidence/
```

---

# 🧠 8. Learning Rules

Throughout this month, follow these principles:

1. **Understand the vulnerability:** Do not memorize payloads without understanding the underlying behavior.
2. **Avoid walkthrough dependency:** Attempt labs independently before looking at hints or solutions.
3. **Understand the HTTP layer:** Inspect requests and responses using Burp Suite.
4. **Think like a tester:** Investigate how application inputs, authentication, authorization and server-side processing work.
5. **Document your findings:** Maintain technical notes and evidence for every important lab.
6. **Understand the impact:** Learn why a vulnerability matters, not just how to reproduce it.
7. **Learn remediation:** Understand how developers can prevent the vulnerability.
8. **Practice responsibly:** Use authorized training environments and follow bug bounty program scope.

---

# 🚀 9. Month 02 Completion Criteria

Month 02 will be considered successfully completed when I can:

- [ ] Explain common SQL injection techniques.
- [ ] Identify SQL injection vulnerabilities in controlled labs.
- [ ] Understand database enumeration and blind SQLi.
- [ ] Complete the outstanding OOB SQLi lab.
- [ ] Identify reflected, stored and DOM-based XSS.
- [ ] Understand XSS execution contexts, sources and sinks.
- [ ] Complete the outstanding DOM-based XSS lab.
- [ ] Explain authentication and authorization mechanisms.
- [ ] Identify session management weaknesses.
- [ ] Test access-control behavior and IDOR in labs.
- [ ] Understand path traversal and file upload vulnerabilities.
- [ ] Identify OS command injection vulnerabilities in labs.
- [ ] Understand SSRF and XXE.
- [ ] Understand CSRF and clickjacking.
- [ ] Solve mixed PortSwigger labs without walkthroughs.
- [ ] Produce at least six professional vulnerability write-ups.

---

## 🎯 Final Month 02 Goal

By the end of these 28 days, I should be able to identify, investigate, reproduce and explain common web application vulnerabilities independently.

I should have a solid understanding of how SQL injection, XSS, authentication weaknesses, broken access controls and other common vulnerabilities work in real applications.

Most importantly, I should have developed the ability to approach a vulnerability methodically, prove its impact, and document it in a professional format suitable for a bug bounty report.

**Next Phase:** [Month 03 — Advanced Web Security & Practical Penetration Testing](../Month-03/README.md)

---

> **Understand the vulnerability → Identify the weakness → Reproduce the issue → Assess the impact → Document the finding → Recommend remediation.**

**Think independently. Test methodically. Document professionally.**
