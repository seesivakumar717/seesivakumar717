<p align="center">
  <img src="./assets/header.svg" width="100%" alt="Tharun Sivakumar · Cybersecurity, threat detection and DevSecOps · Open to internships">
</p>

## `> whoami`

I’m **Tharun Sivakumar**, a third-year B.Tech student studying Computer Science and Engineering (Cyber Security) at Sri Shakthi Institute of Engineering and Technology, Coimbatore.

**How much can you tell about a suspicious email from a screenshot?** That question led me to build Defence Cyber Shield. A screenshot might show an urgent password request while hiding the actual destination of a link. I designed the score to help a reviewer decide what to investigate next.

I’m looking for **SOC and DevSecOps internships** where I can work on alert triage, security automation and cloud infrastructure.

## `> projects.load()`

### [Defence Cyber Shield](https://github.com/seesivakumar717/Defence-cyber-shield)

Users can report suspicious emails without forwarding them. The portal extracts text with OCR, applies phishing rules and opens an incident for high-risk reports.

`Python` · `Flask` · `PostgreSQL` · `OCR`

<details>
<summary>Follow a screenshot through the portal</summary>

```mermaid
flowchart TD
    A[Upload an email screenshot] --> B[Extract visible text with OCR]
    B --> C[Look for urgent language, credential requests and suspicious URLs]
    C --> D{Risk level}
    D -->|Low| E[Show the result]
    D -->|Medium| F[Show a warning]
    D -->|High| G[Open an incident for admin review]
```

</details>

### [BEL SecureChain](https://github.com/seesivakumar717/SecureChain/tree/main/SecureChain)

A hackathon prototype for checking access to restricted facilities. It checks whether a digital identity is still valid, which role the person holds and whether their credentials cover the requested facility.

`TypeScript` · `Solidity` · `Prisma` · `Verifiable credentials`

### [Java CI/CD pipeline](https://github.com/seesivakumar717/Mave_Project1/tree/main/Devops_Maven-main)

My Jenkins pipeline builds a Java calculator with Maven, runs unit tests and archives the JAR. The [Jenkinsfile](https://github.com/seesivakumar717/Mave_Project1/blob/main/Devops_Maven-main/Jenkinsfile) publishes the test results even when a test fails.

`Java` · `Jenkins` · `Maven` · `JUnit` · `Docker`

## `> lab.notes`

| Lab | What I practiced |
| :--- | :--- |
| **Cowrie SSH honeypot** | Connected to a honeypot in my Ubuntu lab and traced the commands from a test session in its event logs. |
| **ESP32 traffic signal** | Used OpenCV and Tesseract to recognize text from a webcam, then tested serial commands to control a model signal. |
| **AWS networking** | Set up a VPC lab and explored how subnets and security groups affect communication between two hosts. |
| **TryHackMe SOC Level 1** | Practicing how to interpret an alert, collect supporting evidence and decide when to escalate. |

<details>
<summary><b>Tools and practice platforms</b></summary>

- **Network and log analysis** — Wireshark, Nmap, Linux logs, journalctl and Cowrie
- **Development** — Java, Python, Flask, SQL, Bash and Git
- **Cloud and delivery** — AWS, Jenkins, Maven, Docker Compose and SonarQube
- **Practice** — TryHackMe, picoCTF and OverTheWire Bandit

</details>

## `> git log`

Latest commits by project

[![Defence Cyber Shield latest commit](https://img.shields.io/github/last-commit/seesivakumar717/Defence-cyber-shield?style=flat-square&label=Defence%20Cyber%20Shield&labelColor=161B22&color=CB3A45)](https://github.com/seesivakumar717/Defence-cyber-shield/commits/main/)
[![SecureChain latest commit](https://img.shields.io/github/last-commit/seesivakumar717/SecureChain?style=flat-square&label=SecureChain&labelColor=161B22&color=CB3A45)](https://github.com/seesivakumar717/SecureChain/commits/main/)
[![Java pipeline latest commit](https://img.shields.io/github/last-commit/seesivakumar717/Mave_Project1?style=flat-square&label=Java%20CI%2FCD&labelColor=161B22&color=CB3A45)](https://github.com/seesivakumar717/Mave_Project1/commits/main/)

[Explore all my repositories →](https://github.com/seesivakumar717?tab=repositories)
