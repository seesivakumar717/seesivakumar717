<!-- GitHub profile README | Tharun Sivakumar | Updated December 2026 -->
<div align="center">
`THARUN // CYBER OPS` 🛡️
Tharun Sivakumar
B.Tech Computer Science & Engineering (Cyber Security) · Third-Year Student  
Sri Shakthi Institute of Engineering and Technology · Coimbatore, India
![GitHub](https://img.shields.io/badge/GitHub-seesivakumar717-111318?style=for-the-badge&logo=github&logoColor=white)
![Cybersecurity](https://img.shields.io/badge/Focus-Cybersecurity-EF4444?style=for-the-badge&labelColor=111318)
![DevSecOps](https://img.shields.io/badge/Learning-DevSecOps-0EA5E9?style=for-the-badge&labelColor=111318)
![SOC](https://img.shields.io/badge/Interest-SOC%20%26%20Blue%20Team-22C55E?style=for-the-badge&labelColor=111318)
`Build securely.`   `Investigate carefully.`   `Keep learning.`
</div>
---
`> whoami`
```text
┌──────────────────────────────────────────────────────────────────────┐
│ operator@tharun:~$ whoami                                           │
│ > Tharun Sivakumar                                                  │
│ > Cyber Security Engineering Student                                │
│ > Interests: SOC | DevSecOps | Cloud | Secure Development            │
│ > Current status: Learning, building, testing, improving             │
└──────────────────────────────────────────────────────────────────────┘
```
I'm a third-year CSE (Cyber Security) student who likes understanding both how attacks happen and how to defend systems. I learn by building hands-on projects, testing tools in my own lab environments, and turning security concepts into practical applications.
My experience includes an OCR-based phishing detection portal, Cowrie honeypot experiments, Jenkins/Docker CI/CD labs, networking practice, and Java problem-solving. I'm exploring career paths in DevSecOps, Cloud Engineering, DevOps, and SOC analysis.
> My approach: learn the fundamentals, build something real, investigate what breaks, and improve it.
---
`> current_focus.status`
🔎 Area	🚀 What I'm doing
Blue Team / SOC	Working through TryHackMe SOC Level 1 topics, investigating logs, and learning alert triage and escalation
DevSecOps / DevOps	Practicing Git, Docker, Jenkins, Maven, SonarQube, and CI/CD pipelines
Cloud / Networking	Learning AWS infrastructure, VPCs, subnets, security groups, and networking basics
Programming	Improving Java logic, DSA, and problem solving; using Python for security-focused projects
Hands-on Security	Practicing authorized CTF and lab challenges with TryHackMe, picoCTF, and OverTheWire
---
`> projects.load()`
🛡️ 01 / Defence Cyber Shield — Phishing Detection & Incident Portal
A security-focused web application for analyzing suspicious email screenshots and escalating high-risk cases.
Problem	My approach
Suspicious emails can be difficult to assess quickly.	Extract text from screenshots, check for phishing indicators, assign a risk score, and provide a structured incident reporting workflow.
What I worked on
Screenshot analysis: OpenCV preprocessing and Tesseract OCR to extract text from uploaded email images.
Risk scoring: Rule-based checks for urgency, suspicious links, greeting patterns, and email authentication clues when available.
Triage: Low, medium, and high-risk classifications, with high-risk cases routed into an admin-facing complaint workflow.
Application: Flask web routes, soldier/admin interfaces, and SQLite-backed records.
Security basics: Password hashing, role-aware access, and CSRF protection in the application workflow.
Tech: `Python` · `Flask` · `OpenCV` · `Tesseract OCR` · `SQLite` · `HTML/CSS/JavaScript`
<details>
<summary><b>🔬 Show project workflow</b></summary>
```mermaid
flowchart TD
    A[User uploads email screenshot] --> B[OpenCV image preprocessing]
    B --> C[Tesseract OCR]
    C --> D[Extracted email text]
    D --> E[Rule-based phishing indicators]
    E --> F{Risk classification}
    F -->|Low| G[Show low-risk result]
    F -->|Medium| H[Show caution alert]
    F -->|High| I[Create incident for admin review]
    G --> J[(Application records)]
    H --> J
    I --> J
```
</details>
Project note: the phishing score uses defined rules; it should not be described as a trained machine-learning model without evidence of one.
---
🍯 02 / Cowrie Honeypot — SSH Attack Observation Lab
A hands-on defensive security lab for observing and understanding suspicious SSH activity.
Set up Cowrie on an Ubuntu-based environment.
Configured and tested the honeypot's SSH listening service in a lab.
Generated test connections and examined captured logs and attacker interactions.
Explored ideas for future alerting, log summarization, and repeated-source detection.
Tech: `Ubuntu Linux` · `Cowrie` · `SSH` · `Python` · `VirtualBox` · `Linux Logs`
<details>
<summary><b>🔬 Show honeypot workflow</b></summary>
```mermaid
flowchart LR
    A[Authorized lab connection] --> B[Cowrie SSH honeypot]
    B --> C[Session and event logs]
    C --> D[Review commands and activity]
    D --> E[Document observations]
```
</details>
---
⚙️ 03 / CI/CD & DevSecOps Practice — Jenkins, Maven, Docker
A set of practical pipeline and containerization exercises.
Created and tested Jenkins pipeline stages for source checkout, Maven builds, and tests.
Practiced publishing test results and building Docker images.
Worked with branch and build parameters in pipeline configurations.
Set up Jenkins and SonarQube lab environments to explore code-quality and security analysis workflows.
Ran multi-container applications with Docker Compose.
Tech: `Jenkins` · `Maven` · `Docker` · `Docker Compose` · `Git` · `GitHub` · `SonarQube` · `Java`
<details>
<summary><b>🔬 Show pipeline concept</b></summary>
```mermaid
flowchart LR
    A[Git repository] --> B[Jenkins]
    B --> C[Maven build and tests]
    C --> D[Review test reports]
    D --> E[Docker image build]
    E --> F[Lab deployment]
```
</details>
---
🚦 04 / ESP32 OCR Traffic Signal — Prototype
A computer-vision and IoT experiment exploring emergency-vehicle priority signaling.
Used a webcam with Python, OpenCV, and Tesseract to detect specific text or markers.
Connected the detection logic to an ESP32 and a red/yellow/green signal module.
Tested serial commands and hardware connections, and investigated LED control issues during prototyping.
Tech: `ESP32` · `Python` · `OpenCV` · `Tesseract OCR` · `Arduino` · `Serial Communication`
> These are hands-on academic and personal learning projects, not claims of production deployment.
Explore my GitHub repositories
---
`> skills.enumerate()`
<details open>
<summary><b>🛡️ Cybersecurity & SOC</b></summary>
Area	Tools / Concepts
Network analysis	Wireshark, Nmap, TCP/IP, DNS, HTTP/HTTPS
Security testing	Burp Suite fundamentals, OWASP concepts, authorized labs
Defensive analysis	Linux logs, `journalctl`, phishing indicators, alert triage
Hands-on labs	TryHackMe, picoCTF, OverTheWire Bandit, Kali Linux
Security tools	Cowrie honeypot, VirusTotal analysis exercises
</details>
<details>
<summary><b>💻 Languages & Software Development</b></summary>
Technology	How I use it
Java	Problem solving, loops, arrays, OOP fundamentals, coding practice
Python	OCR, automation, cybersecurity projects
Flask	Backend routes and web applications
SQL / SQLite	Application data storage and queries
HTML, CSS, JavaScript	Project interfaces
Bash / PowerShell	Lab commands and scripting practice
</details>
<details>
<summary><b>☁️ Cloud, DevOps & DevSecOps</b></summary>
Technology	Experience
AWS	Learning EC2, VPCs, subnets, security groups, core cloud concepts
Docker & Docker Compose	Container images, running containers, multi-container labs
Jenkins	CI/CD pipeline practice
Maven	Java project builds and testing
SonarQube	Setup and integration experiments
Git & GitHub	Source control and collaboration workflow
Linux & VirtualBox	Kali/Ubuntu labs and virtual machines
</details>
---
`> lab_progress.inspect()`
Platform	My learning experience
OverTheWire — Bandit	Linux file discovery, permissions, encoding, archive extraction, networking and SSH challenges
TryHackMe	Networking fundamentals, Linux exercises, and SOC Level 1 learning
picoCTF	Cryptography, forensics, Git, and general CTF problem solving
OWASP Mobile Security labs	Exploring Android crackmes and application analysis in practice environments
I only list courses, challenges, and certifications as completed when I can verify completion.
---
`> security_workflow.inspect()`
<details>
<summary><b>🔍 How I approach a security investigation</b></summary>
```text
1. UNDERSTAND   → Define the asset, objective, and possible threat.
2. COLLECT      → Gather relevant logs, traffic, or application evidence.
3. ANALYZE      → Look for indicators, suspicious patterns, and context.
4. VALIDATE     → Check findings and reduce false positives.
5. REPORT       → Explain the risk, evidence, and next action clearly.
6. IMPROVE      → Learn from the investigation and refine the workflow.

All security testing is limited to systems and lab environments where
I have permission to test.
```
</details>
<details>
<summary><b>📚 My learning roadmap</b></summary>
[x] Start hands-on Linux and networking practice
[x] Build an OCR-based security application prototype
[x] Experiment with Cowrie SSH honeypots
[x] Practice Jenkins, Docker, and Maven workflows
[ ] Continue TryHackMe SOC Level 1 training
[ ] Improve Java DSA and core programming fundamentals
[ ] Build more security automation and log analysis projects
[ ] Strengthen AWS and secure CI/CD skills
</details>
---
`> github_analytics.render()`
<div align="center">
![GitHub Profile](https://img.shields.io/badge/View-My%20GitHub%20Profile-EF4444?style=for-the-badge&logo=github&logoColor=white)
<img src="https://github-readme-stats.vercel.app/api?username=seesivakumar717&show_icons=true&theme=github_dark&hide_border=true" alt="Tharun's GitHub stats" height="160" />
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=seesivakumar717&layout=compact&theme=github_dark&hide_border=true" alt="Tharun's top GitHub languages" height="160" />
<img src="https://github-readme-activity-graph.vercel.app/graph?username=seesivakumar717&theme=github-compact&hide_border=true" alt="Tharun's contribution activity graph" width="95%" />
<sub>If an external stats card is temporarily unavailable, visit my GitHub profile using the link above.</sub>
</div>
---
`> connect.init()`
<div align="center">
I'm interested in cybersecurity internships, SOC learning, DevSecOps projects, cloud engineering, and collaborating with other learners.
![GitHub](https://img.shields.io/badge/GitHub-Connect-111318?style=for-the-badge&logo=github&logoColor=white)
![Repositories](https://img.shields.io/badge/Explore-Projects-EF4444?style=for-the-badge&logo=github&logoColor=white)
```text
operator@tharun:~$ echo "Learn. Build. Defend. Repeat."
Learn. Build. Defend. Repeat.
```
<sub>THARUN // CYBER OPS · Updated December 2026 · Projects and skills described without fabricated metrics or credentials.</sub>
![Profile Views](https://komarev.com/ghpvc/?username=seesivakumar717&style=flat-square&color=EF4444&label=Profile+Views)
</div>
