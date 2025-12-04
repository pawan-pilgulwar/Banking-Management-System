# BANKING MANAGEMENT SYSTEM
## A Database Management System Project Report

---

**Submitted in partial fulfillment of the requirements for**  
**Database Management Systems Course**

---

**Submitted By:**  
[Student Name]  
[Roll Number]  
[Department]  
[University Name]

**Academic Year:** 2024-2025

---

## CERTIFICATE

This is to certify that the project report entitled **"Banking Management System"** submitted by **[Student Name]** in partial fulfillment of the requirements for the course **Database Management Systems** is a bonafide work carried out under my supervision and guidance.

The project demonstrates practical implementation of database concepts including relational schema design, CRUD operations, transaction management, and security implementations.

---

**Guide Name:**  
**Designation:**  
**Department:**  
**Date:**

---

## ACKNOWLEDGEMENT

I would like to express my sincere gratitude to all those who have contributed to the successful completion of this project. First and foremost, I am deeply thankful to my project guide **[Guide Name]** for their invaluable guidance, continuous support, and encouragement throughout the development of this Banking Management System.

I extend my heartfelt thanks to **[HOD Name]**, Head of the Department, for providing the necessary facilities and resources that made this project possible. I am also grateful to all the faculty members of the Department of **[Department Name]** for their constructive feedback and suggestions during various stages of the project.

I would like to acknowledge the support of my peers and classmates who provided valuable insights and helped in testing the system. Their feedback was instrumental in identifying and resolving issues during the development phase.

Finally, I am thankful to my family and friends for their constant encouragement and moral support throughout this journey.

---

**[Student Name]**  
**Date:**

---

## ABSTRACT

The Banking Management System is developed to provide users with a secure, reliable, and efficient platform for managing essential banking operations digitally. With increasing digital transformation in the financial sector, this system aims to simplify customer banking activities such as account creation, balance inquiries, deposits, withdrawals, transfers, and transaction tracking. It ensures that customers, administrators, and bank staff can perform their respective tasks smoothly through a structured and user-friendly interface.

The system is built using Flask (Python) on the backend to manage business logic, authentication, and database operations, while MySQL is used to store customer, account, and transaction data securely. The frontend interface is designed using HTML with TailwindCSS, delivering a clean, responsive, and modern user experience. The system emphasizes security through password hashing, session management, and safe database queries. By integrating a user-friendly interface with reliable backend processing, the Banking Management System demonstrates core DBMS concepts including CRUD operations, relational schema design, foreign key constraints, and consistent transaction handling.

The Banking Management System includes essential modules such as user authentication, account management, transaction processing, and complete transaction history maintenance. Admin users can manage account creation requests, while customers can access their dashboards to perform digital banking activities in real-time. The project can be extended with additional features like loan management, staff activity logs, data analytics, and automated reports.

This project serves as a practical demonstration of how database management principles can be applied to solve real-world problems in the banking domain. It showcases the implementation of normalized database design, ACID transaction properties, role-based access control, and audit trail mechanisms. The system is designed to be scalable, maintainable, and secure, making it suitable for educational purposes as well as a foundation for more complex banking applications.

---


## TABLE OF CONTENTS

| Chapter | Title | Page |
|---------|-------|------|
| | **Certificate** | i |
| | **Acknowledgement** | ii |
| | **Abstract** | iii |
| | **Table of Contents** | iv |
| | **List of Figures** | vi |
| | **List of Tables** | vii |
| **1** | **INTRODUCTION** | 1 |
| 1.1 | Overview | 1 |
| 1.2 | Purpose and Scope | 2 |
| 1.3 | Objectives | 2 |
| 1.4 | Problem Statement | 3 |
| 1.5 | Motivation | 3 |
| **2** | **LITERATURE REVIEW** | 4 |
| 2.1 | Existing Banking Systems | 4 |
| 2.2 | Technology Evolution | 5 |
| 2.3 | Security Considerations | 5 |
| **3** | **SYSTEM ANALYSIS** | 6 |
| 3.1 | Feasibility Study | 6 |
| 3.2 | Requirements Analysis | 7 |
| 3.3 | Functional Requirements | 8 |
| 3.4 | Non-Functional Requirements | 9 |
| **4** | **SYSTEM DESIGN** | 10 |
| 4.1 | System Architecture | 10 |
| 4.2 | Database Design | 11 |
| 4.3 | ER Diagram | 13 |
| 4.4 | Schema Design | 14 |
| 4.5 | Use Case Diagram | 16 |
| 4.6 | Sequence Diagrams | 17 |
| 4.7 | Data Flow Diagram | 19 |
| **5** | **TECHNOLOGY STACK** | 20 |
| 5.1 | Backend Technologies | 20 |
| 5.2 | Frontend Technologies | 21 |
| 5.3 | Database Management System | 21 |
| 5.4 | Development Tools | 22 |
| **6** | **IMPLEMENTATION** | 23 |
| 6.1 | Development Methodology | 23 |
| 6.2 | Module Implementation | 24 |
| 6.3 | Security Implementation | 26 |
| 6.4 | Code Structure | 27 |
| **7** | **TESTING** | 28 |
| 7.1 | Testing Strategy | 28 |
| 7.2 | Test Cases | 29 |
| 7.3 | Results and Analysis | 30 |
| **8** | **RESULTS AND SCREENSHOTS** | 31 |
| 8.1 | User Interface | 31 |
| 8.2 | Admin Dashboard | 32 |
| 8.3 | Transaction Processing | 33 |
| **9** | **CONCLUSION AND FUTURE SCOPE** | 34 |
| 9.1 | Conclusion | 34 |
| 9.2 | Limitations | 35 |
| 9.3 | Future Enhancements | 35 |
| **10** | **REFERENCES** | 36 |

---

## LIST OF FIGURES

| Figure No. | Title | Page |
|------------|-------|------|
| 4.1 | System Architecture Diagram | 10 |
| 4.2 | Entity Relationship Diagram | 13 |
| 4.3 | Database Schema | 14 |
| 4.4 | Use Case Diagram | 16 |
| 4.5 | Login Sequence Diagram | 17 |
| 4.6 | Transaction Sequence Diagram | 18 |
| 4.7 | Data Flow Diagram - Level 0 | 19 |
| 4.8 | Data Flow Diagram - Level 1 | 19 |
| 8.1 | Login Page | 31 |
| 8.2 | Customer Dashboard | 31 |
| 8.3 | Admin Dashboard | 32 |
| 8.4 | Transaction Page | 33 |
| 8.5 | Loan Application Page | 33 |

---

## LIST OF TABLES

| Table No. | Title | Page |
|-----------|-------|------|
| 3.1 | Functional Requirements | 8 |
| 3.2 | Non-Functional Requirements | 9 |
| 4.1 | Users Table Structure | 14 |
| 4.2 | Accounts Table Structure | 15 |
| 4.3 | Transactions Table Structure | 15 |
| 4.4 | Loans Table Structure | 15 |
| 5.1 | Technology Stack Summary | 22 |
| 7.1 | Test Case Summary | 29 |

---


# CHAPTER 1: INTRODUCTION

## 1.1 Overview

In today's rapidly evolving digital landscape, the banking sector has undergone a significant transformation. Traditional banking methods, which relied heavily on manual processes and physical presence, are being replaced by sophisticated digital systems that offer convenience, speed, and accessibility. The Banking Management System represents a modern approach to managing banking operations through a comprehensive web-based platform.

This project aims to bridge the gap between traditional banking practices and contemporary technological requirements. It provides a complete solution for managing customer accounts, processing transactions, handling loan applications, and maintaining comprehensive audit trails. The system is designed to serve multiple stakeholders including customers who need to perform daily banking activities, administrators who oversee operations, and bank staff who manage customer requests.

The Banking Management System is built on the foundation of robust database management principles. It demonstrates the practical application of concepts such as relational database design, normalization, ACID properties, transaction management, and data integrity constraints. By implementing these core database concepts, the system ensures data consistency, reliability, and security across all operations.

The web-based nature of the application makes it accessible from anywhere with an internet connection, eliminating the need for customers to visit physical bank branches for routine transactions. This not only saves time for customers but also reduces operational costs for banks. The system provides real-time updates on account balances, transaction history, and loan status, giving users complete visibility into their financial activities.

Security is a paramount concern in any banking application. This system implements multiple layers of security including password hashing using industry-standard algorithms, session-based authentication, role-based access control, and SQL injection prevention through parameterized queries. Every critical action is logged in an audit trail, providing accountability and enabling forensic analysis if needed.

The architecture of the system follows the Model-View-Controller (MVC) pattern, which separates business logic from presentation and data layers. This separation makes the codebase more maintainable, testable, and scalable. The backend is powered by Flask, a lightweight yet powerful Python web framework, while MySQL serves as the relational database management system. The frontend utilizes modern HTML5 and TailwindCSS to deliver a responsive and intuitive user interface.

## 1.2 Purpose and Scope

### Purpose

The primary purpose of developing the Banking Management System is to create a practical, functional application that demonstrates the implementation of database management concepts in a real-world scenario. This project serves multiple purposes:

**Educational Purpose:** It provides hands-on experience in designing and implementing a complete database-driven application, covering all aspects from requirements analysis to deployment.

**Practical Application:** The system addresses real banking needs by automating routine operations such as deposits, withdrawals, transfers, and loan processing.

**Skill Development:** Through this project, developers gain expertise in full-stack web development, database design, security implementation, and software engineering best practices.

**Research and Innovation:** The project explores modern approaches to banking system design, incorporating features like email notifications, OTP verification, and fraud detection.

### Scope

The scope of this Banking Management System encompasses the following areas:

**User Management:** The system supports two types of users - customers and administrators. Customers can register, verify their email through OTP, and access their accounts. Administrators have elevated privileges to manage the entire system.

**Account Operations:** Customers can perform essential banking operations including checking account balance, depositing money, withdrawing funds (subject to daily limits), and transferring money to other accounts within the system.

**Transaction Management:** All financial transactions are recorded with complete details including timestamp, amount, type, and reference information. Customers can view their transaction history and generate account statements.

**Loan Services:** The system provides a complete loan management module where customers can apply for various types of loans (personal, home, car, education, business). Administrators can review applications and approve or reject them based on eligibility criteria.

**KYC Verification:** Know Your Customer (KYC) is an essential requirement for banking services. The system allows customers to submit their KYC documents (Aadhaar and PAN details) for manual verification by administrators.

**Email Notifications:** Automated email notifications keep customers informed about important activities such as successful registration, transaction confirmations, loan status updates, and security alerts.

**Administrative Controls:** Administrators have access to comprehensive dashboards showing system statistics, customer lists, transaction monitoring, loan applications, and audit logs. They can manage customer accounts, approve KYC submissions, and handle loan requests.

**Security and Audit:** The system maintains detailed audit logs of all critical actions, implements fraud detection mechanisms, and ensures data security through encryption and access controls.

**Reporting:** Users can generate transaction statements for specific date ranges, view loan repayment schedules, and access account summaries.

The system is designed to be scalable and extensible, allowing for future enhancements such as mobile applications, advanced analytics, credit scoring, and integration with external payment gateways.

## 1.3 Objectives

The Banking Management System project is developed with the following specific objectives:

1. **Implement Core Banking Functions:** To create a fully functional banking system that handles essential operations including account creation, deposits, withdrawals, transfers, and balance inquiries with accuracy and reliability.

2. **Demonstrate Database Concepts:** To practically apply database management principles such as normalization, referential integrity, ACID transactions, indexing, and query optimization in a real-world application.

3. **Ensure Data Security:** To implement robust security measures including password hashing, session management, SQL injection prevention, and role-based access control to protect sensitive financial data.

4. **Provide User-Friendly Interface:** To design an intuitive and responsive web interface that makes banking operations simple and accessible for users with varying levels of technical expertise.

5. **Maintain Transaction Integrity:** To ensure that all financial transactions follow ACID properties (Atomicity, Consistency, Isolation, Durability), preventing data corruption and maintaining accurate account balances.

6. **Enable Administrative Oversight:** To provide administrators with comprehensive tools for managing customers, monitoring transactions, detecting fraud, and maintaining system health.

7. **Implement Audit Trail:** To maintain detailed logs of all system activities, enabling accountability, compliance, and forensic analysis when needed.

8. **Support Loan Management:** To create a complete loan processing workflow from application submission to approval/rejection and disbursement.

9. **Automate Notifications:** To keep users informed about their account activities through automated email notifications for transactions, loan updates, and security alerts.

10. **Follow Best Practices:** To adhere to software engineering best practices including modular design, code documentation, error handling, and version control.

## 1.4 Problem Statement

Traditional banking systems face several challenges that impact both customers and financial institutions:

**Manual Processes:** Many banking operations still require physical presence at branches, leading to long queues, wasted time, and limited service hours. Customers cannot perform transactions outside banking hours or from remote locations.

**Paper-Based Records:** Maintaining physical records is cumbersome, error-prone, and requires significant storage space. Retrieving historical transaction data is time-consuming and inefficient.

**Limited Accessibility:** Customers living in remote areas or those with mobility constraints face difficulties accessing banking services. The lack of digital channels restricts financial inclusion.

**Security Concerns:** Manual handling of sensitive information increases the risk of data breaches, fraud, and unauthorized access. Paper-based systems are vulnerable to physical damage and loss.

**Operational Inefficiency:** Banks incur high operational costs due to manual processing, physical infrastructure, and staffing requirements. This inefficiency is often passed on to customers through fees and charges.

**Lack of Real-Time Information:** Customers cannot instantly check their account balance, transaction status, or loan application progress. They must visit branches or call customer service for updates.

**Inconsistent Data:** Multiple entry points and manual data handling lead to inconsistencies, duplicate records, and reconciliation challenges.

**Limited Audit Trail:** Tracking who performed what action and when becomes difficult in manual systems, making fraud detection and compliance reporting challenging.

The Banking Management System addresses these problems by providing a digital platform that automates banking operations, ensures data consistency, provides 24/7 accessibility, implements strong security measures, and maintains comprehensive audit trails.

## 1.5 Motivation

The motivation behind developing this Banking Management System stems from multiple factors:

**Digital Transformation:** The global shift towards digitalization in the financial sector presents an opportunity to learn and implement modern banking technologies. Understanding how digital banking works is crucial for anyone pursuing a career in fintech or software development.

**Practical Learning:** While theoretical knowledge of database management is important, building a real-world application provides invaluable hands-on experience. This project allows for the practical application of concepts learned in the classroom.

**Problem-Solving:** The challenges faced by traditional banking systems present interesting technical problems to solve. Implementing features like ACID transactions, concurrent access handling, and fraud detection requires creative thinking and technical expertise.

**Career Relevance:** Banking and financial technology are among the fastest-growing sectors in the IT industry. Experience in developing banking applications is highly valued by employers and opens up numerous career opportunities.

**Social Impact:** By creating accessible digital banking solutions, we contribute to financial inclusion, enabling more people to access banking services regardless of their location or physical abilities.

**Technical Challenge:** Building a secure, scalable, and reliable banking system involves working with multiple technologies, implementing complex business logic, and ensuring data integrity. This technical challenge is both motivating and rewarding.

**Innovation Opportunity:** The project provides a platform for experimenting with new features such as email notifications, OTP verification, fraud detection, and automated reporting, fostering innovation and creativity.

**Portfolio Development:** A well-implemented banking system serves as an excellent portfolio project, demonstrating technical skills, problem-solving abilities, and understanding of real-world application development.

The combination of these motivating factors drives the development of a comprehensive, secure, and user-friendly Banking Management System that not only fulfills academic requirements but also provides practical value and learning opportunities.

---


# CHAPTER 2: LITERATURE REVIEW

## 2.1 Existing Banking Systems

The evolution of banking systems has been remarkable over the past few decades. Understanding existing systems and their approaches helps in designing better solutions and avoiding common pitfalls.

### Traditional Core Banking Systems

Core banking systems have been the backbone of financial institutions for many years. These systems, often built on mainframe computers, handle critical operations such as account management, transaction processing, and ledger maintenance. While robust and reliable, traditional core banking systems face challenges in terms of:

- **Legacy Technology:** Many systems run on outdated technology stacks that are difficult to maintain and integrate with modern applications.
- **Limited Flexibility:** Adding new features or modifying existing functionality requires significant time and resources.
- **User Experience:** The interfaces are often complex and not user-friendly, designed for bank employees rather than customers.
- **Integration Challenges:** Connecting with modern digital channels, mobile apps, and third-party services is complicated.

### Modern Digital Banking Platforms

The rise of fintech companies and digital-first banks has introduced new approaches to banking systems:

**Cloud-Based Architecture:** Modern systems leverage cloud infrastructure for scalability, reliability, and cost-effectiveness. This allows banks to handle varying loads and expand services without significant capital investment.

**Microservices Design:** Instead of monolithic applications, contemporary banking systems use microservices architecture where different functionalities are separated into independent services. This improves maintainability and allows teams to work on different components simultaneously.

**API-First Approach:** Modern banking platforms expose their functionality through well-documented APIs, enabling integration with mobile apps, third-party services, and partner systems.

**Real-Time Processing:** Unlike batch processing in traditional systems, modern platforms process transactions in real-time, providing instant updates to customers.

### Open Banking Initiatives

Open banking represents a paradigm shift in how banking services are delivered. It mandates that banks provide secure access to customer data through APIs, enabling third-party developers to build innovative financial services. This has led to:

- Increased competition and innovation in financial services
- Better customer experiences through integrated applications
- Enhanced financial management tools
- Improved transparency and customer control over data

### Mobile Banking Applications

The proliferation of smartphones has made mobile banking the primary channel for many customers. Mobile banking apps provide:

- Instant access to account information
- Quick fund transfers and bill payments
- Biometric authentication for enhanced security
- Push notifications for transaction alerts
- Location-based services like ATM finders

### Challenges in Current Systems

Despite advancements, existing banking systems face several challenges:

**Security Threats:** Cyber attacks, phishing, and fraud attempts are constantly evolving, requiring continuous security updates and monitoring.

**Regulatory Compliance:** Banks must comply with numerous regulations regarding data protection, anti-money laundering, and customer privacy, which varies across jurisdictions.

**Legacy System Integration:** Many banks struggle to integrate their legacy core banking systems with modern digital channels, leading to inconsistent customer experiences.

**Scalability Issues:** Handling peak loads during high-traffic periods while maintaining performance is challenging for many systems.

**Data Management:** Managing vast amounts of customer data, transaction records, and audit logs while ensuring data quality and accessibility is complex.

## 2.2 Technology Evolution

The technology landscape for banking systems has evolved significantly:

### Database Technologies

**Relational Databases:** MySQL, PostgreSQL, and Oracle have been the traditional choice for banking applications due to their ACID compliance, reliability, and mature ecosystem. They excel at handling structured data and complex transactions.

**NoSQL Databases:** For specific use cases like session management, caching, and handling unstructured data, NoSQL databases like MongoDB and Redis are increasingly used alongside relational databases.

**In-Memory Databases:** Technologies like Redis and Memcached are used for caching frequently accessed data, reducing database load and improving response times.

### Backend Frameworks

**Python Frameworks:** Flask and Django have gained popularity for building banking applications due to Python's readability, extensive libraries, and strong community support. Flask, being lightweight and flexible, is ideal for building RESTful APIs and microservices.

**Java Frameworks:** Spring Boot remains a popular choice for enterprise banking applications due to its robustness, security features, and extensive ecosystem.

**Node.js:** For real-time applications and high-concurrency scenarios, Node.js provides excellent performance and scalability.

### Frontend Technologies

**Modern JavaScript Frameworks:** React, Angular, and Vue.js have revolutionized frontend development, enabling the creation of responsive, interactive user interfaces.

**CSS Frameworks:** TailwindCSS, Bootstrap, and Material-UI provide pre-built components and utilities for rapid UI development.

**Progressive Web Apps (PWAs):** PWAs combine the best of web and mobile apps, offering offline functionality, push notifications, and app-like experiences.

### Security Technologies

**Encryption:** SSL/TLS for data in transit and AES encryption for data at rest have become standard practices.

**Authentication:** Multi-factor authentication (MFA), biometric authentication, and OAuth 2.0 are widely adopted for securing user access.

**Tokenization:** Sensitive data like card numbers are tokenized to reduce the risk of data breaches.

## 2.3 Security Considerations

Security is paramount in banking applications. Several security considerations have been identified through literature review:

### Authentication and Authorization

**Password Security:** Passwords must be hashed using strong algorithms like bcrypt, scrypt, or Argon2. Plain text or weakly hashed passwords are unacceptable.

**Session Management:** Sessions should have appropriate timeouts, be protected against hijacking, and use secure cookies with HttpOnly and Secure flags.

**Role-Based Access Control (RBAC):** Different user roles (customer, admin, staff) should have clearly defined permissions, preventing unauthorized access to sensitive functions.

### Data Protection

**Encryption:** Sensitive data should be encrypted both in transit (using HTTPS) and at rest (database encryption).

**Data Masking:** When displaying sensitive information like account numbers, partial masking should be used (e.g., XXXX-XXXX-1234).

**Secure Communication:** All communication between client and server should use HTTPS with valid SSL certificates.

### Transaction Security

**ACID Compliance:** All financial transactions must follow ACID properties to prevent data corruption and ensure consistency.

**Idempotency:** Transaction endpoints should be idempotent, meaning repeated requests with the same parameters should not create duplicate transactions.

**Audit Logging:** Every transaction and critical action should be logged with details including user, timestamp, IP address, and action performed.

### Vulnerability Prevention

**SQL Injection:** Use parameterized queries or ORM frameworks to prevent SQL injection attacks.

**Cross-Site Scripting (XSS):** Sanitize user inputs and escape outputs to prevent XSS attacks.

**Cross-Site Request Forgery (CSRF):** Implement CSRF tokens for state-changing operations.

**Rate Limiting:** Implement rate limiting to prevent brute force attacks and denial of service.

### Compliance and Standards

**PCI DSS:** Payment Card Industry Data Security Standard compliance is mandatory for handling card data.

**GDPR:** General Data Protection Regulation compliance is required for handling personal data of EU citizens.

**ISO 27001:** Information security management standards provide a framework for securing banking systems.

**SOC 2:** Service Organization Control 2 certification demonstrates commitment to security, availability, and confidentiality.

### Fraud Detection

**Anomaly Detection:** Monitor transaction patterns to identify unusual activities such as large withdrawals, multiple failed login attempts, or transactions from unusual locations.

**Velocity Checks:** Limit the number of transactions within a specific time period to prevent automated attacks.

**Device Fingerprinting:** Track devices used for accessing accounts to detect unauthorized access.

The literature review reveals that successful banking systems combine robust technology stacks, strong security measures, user-friendly interfaces, and compliance with regulatory standards. These insights have been incorporated into the design and implementation of our Banking Management System.

---


# CHAPTER 3: SYSTEM ANALYSIS

## 3.1 Feasibility Study

Before embarking on the development of the Banking Management System, a comprehensive feasibility study was conducted to assess the viability of the project from multiple perspectives.

### Technical Feasibility

The technical feasibility analysis examines whether the required technology and expertise are available to develop the system successfully.

**Available Technologies:** The project utilizes well-established and mature technologies including Python Flask for backend development, MySQL for database management, and HTML/TailwindCSS for frontend design. All these technologies are open-source, well-documented, and have strong community support.

**Development Skills:** The required skills for this project include Python programming, SQL database design, web development (HTML/CSS/JavaScript), and understanding of security principles. These skills are readily available and can be acquired through online resources and documentation.

**Infrastructure Requirements:** The system can be developed and tested on standard development machines. For deployment, it requires a web server (Apache/Nginx), Python runtime environment, and MySQL database server, all of which are freely available and widely supported.

**Integration Capabilities:** The system is designed to be modular, allowing for easy integration with external services such as email servers, SMS gateways, and payment processors in the future.

**Conclusion:** The project is technically feasible with available technologies, skills, and infrastructure.

### Economic Feasibility

Economic feasibility assesses the cost-effectiveness of developing and maintaining the system.

**Development Costs:** The primary cost is the time invested in development. Since the project uses open-source technologies, there are no licensing fees. The development can be done on existing hardware without additional investment.

**Operational Costs:** Running the system requires hosting services, which can start with free or low-cost options for development and testing. Production deployment would require more robust hosting, but costs remain reasonable with cloud providers offering pay-as-you-go models.

**Maintenance Costs:** The system is designed to be maintainable with clear code structure, documentation, and modular architecture. Maintenance can be performed by developers with standard web development skills.

**Return on Investment:** For educational purposes, the return is in terms of learning and skill development. For commercial deployment, the system reduces operational costs by automating manual processes, reducing staffing requirements, and improving efficiency.

**Conclusion:** The project is economically feasible with minimal upfront investment and reasonable operational costs.

### Operational Feasibility

Operational feasibility examines whether the system will be accepted and used effectively by its intended users.

**User Acceptance:** The system provides a familiar banking interface that users are accustomed to from other online banking platforms. The learning curve is minimal, making adoption easier.

**Ease of Use:** The interface is designed to be intuitive with clear navigation, helpful messages, and straightforward workflows. Users can perform common tasks with minimal clicks.

**Training Requirements:** Customers require minimal training as the interface is self-explanatory. Administrators may need brief training on system management features, but the admin panel is designed to be user-friendly.

**Organizational Impact:** The system automates many manual processes, freeing up staff to focus on customer service and complex tasks. This improves overall organizational efficiency.

**Conclusion:** The system is operationally feasible with high potential for user acceptance and organizational benefit.

### Legal and Regulatory Feasibility

This aspect examines compliance with legal and regulatory requirements.

**Data Protection:** The system implements security measures to protect customer data, aligning with data protection regulations. Password hashing, secure sessions, and access controls are in place.

**Audit Requirements:** The system maintains comprehensive audit logs of all critical actions, supporting compliance with banking regulations that require transaction tracking and accountability.

**Privacy Compliance:** User data is collected only for legitimate banking purposes and is protected against unauthorized access.

**Intellectual Property:** All technologies used are open-source with permissive licenses, avoiding any intellectual property concerns.

**Conclusion:** The system is designed with legal and regulatory compliance in mind, though specific deployment would require review against local banking regulations.

### Schedule Feasibility

Schedule feasibility assesses whether the project can be completed within the available timeframe.

**Project Timeline:** The project is divided into phases including requirements analysis, design, implementation, testing, and documentation. Each phase has realistic time allocations.

**Resource Availability:** Development resources (developers, tools, infrastructure) are available throughout the project timeline.

**Risk Buffer:** The schedule includes buffer time for handling unexpected challenges, bugs, and revisions.

**Milestone Tracking:** Clear milestones are defined for each phase, allowing for progress monitoring and timely course corrections.

**Conclusion:** The project schedule is realistic and achievable within the allocated timeframe.

## 3.2 Requirements Analysis

Requirements analysis is a critical phase that identifies what the system should do and the constraints it must operate within. This analysis was conducted through studying existing banking systems, understanding user needs, and considering technical constraints.

### Stakeholder Identification

The Banking Management System serves multiple stakeholders:

**Customers:** Individuals who use the system to manage their bank accounts, perform transactions, apply for loans, and access banking services.

**Administrators:** Bank staff who manage the system, approve customer requests, monitor transactions, and handle customer issues.

**System Administrators:** Technical staff responsible for maintaining the system, ensuring uptime, and managing infrastructure.

**Regulatory Bodies:** Organizations that require compliance reporting, audit trails, and adherence to banking regulations.

### Requirements Gathering Methods

Several methods were employed to gather requirements:

**Literature Review:** Studying existing banking systems, academic papers, and industry best practices to understand standard features and approaches.

**Use Case Analysis:** Identifying common banking scenarios and workflows to determine required functionality.

**Security Analysis:** Researching security requirements for financial applications to ensure adequate protection measures.

**Technical Documentation:** Reviewing documentation for Flask, MySQL, and related technologies to understand capabilities and limitations.

### Requirements Prioritization

Requirements were prioritized using the MoSCoW method:

**Must Have:** Core banking functions (login, account management, transactions), security features, and database integrity.

**Should Have:** Loan management, KYC verification, email notifications, and audit logging.

**Could Have:** Advanced reporting, data analytics, and fraud detection alerts.

**Won't Have (for now):** Mobile app, SMS notifications, integration with external payment gateways, and advanced AI-based features.

## 3.3 Functional Requirements

Functional requirements define what the system should do. These are organized by module:

### User Authentication Module

| Req ID | Requirement | Priority |
|--------|-------------|----------|
| FR-1.1 | System shall allow users to register with email, password, full name, and phone number | Must Have |
| FR-1.2 | System shall send OTP to email for verification during registration | Must Have |
| FR-1.3 | System shall verify OTP within 10 minutes of generation | Must Have |
| FR-1.4 | System shall hash passwords before storing in database | Must Have |
| FR-1.5 | System shall allow users to login with email and password | Must Have |
| FR-1.6 | System shall maintain user sessions for 30 minutes | Must Have |
| FR-1.7 | System shall allow users to logout | Must Have |
| FR-1.8 | System shall support two user roles: customer and admin | Must Have |

### Account Management Module

| Req ID | Requirement | Priority |
|--------|-------------|----------|
| FR-2.1 | System shall automatically create a savings account upon user registration | Must Have |
| FR-2.2 | System shall generate unique 12-digit account numbers | Must Have |
| FR-2.3 | System shall display current account balance | Must Have |
| FR-2.4 | System shall show account details including account number and type | Must Have |
| FR-2.5 | System shall allow viewing of recent transactions | Must Have |
| FR-2.6 | System shall generate account statements for specified date ranges | Should Have |

### Transaction Processing Module

| Req ID | Requirement | Priority |
|--------|-------------|----------|
| FR-3.1 | System shall allow customers to deposit money into their accounts | Must Have |
| FR-3.2 | System shall allow customers to withdraw money from their accounts | Must Have |
| FR-3.3 | System shall enforce daily withdrawal limit of ₹50,000 | Must Have |
| FR-3.4 | System shall allow customers to transfer money to other accounts | Must Have |
| FR-3.5 | System shall enforce daily transfer limit of ₹1,00,000 | Must Have |
| FR-3.6 | System shall maintain minimum balance of ₹1,000 | Must Have |
| FR-3.7 | System shall validate sufficient balance before withdrawal/transfer | Must Have |
| FR-3.8 | System shall use ACID transactions for fund transfers | Must Have |
| FR-3.9 | System shall record all transactions with timestamp and details | Must Have |
| FR-3.10 | System shall send email notifications for all transactions | Should Have |

### Loan Management Module

| Req ID | Requirement | Priority |
|--------|-------------|----------|
| FR-4.1 | System shall allow customers to apply for loans | Should Have |
| FR-4.2 | System shall support multiple loan types (personal, home, car, education, business) | Should Have |
| FR-4.3 | System shall capture loan amount, duration, and purpose | Should Have |
| FR-4.4 | System shall allow customers to view their loan applications | Should Have |
| FR-4.5 | System shall allow admins to approve or reject loan applications | Should Have |
| FR-4.6 | System shall credit approved loan amount to customer account | Should Have |
| FR-4.7 | System shall send email notifications for loan status updates | Should Have |

### KYC Verification Module

| Req ID | Requirement | Priority |
|--------|-------------|----------|
| FR-5.1 | System shall allow customers to submit KYC details (Aadhaar and PAN) | Should Have |
| FR-5.2 | System shall allow only one KYC submission per customer | Should Have |
| FR-5.3 | System shall allow admins to approve or reject KYC submissions | Should Have |
| FR-5.4 | System shall display KYC status to customers | Should Have |

### Administrative Module

| Req ID | Requirement | Priority |
|--------|-------------|----------|
| FR-6.1 | System shall provide admin dashboard with system statistics | Must Have |
| FR-6.2 | System shall allow admins to view all customers | Must Have |
| FR-6.3 | System shall allow admins to activate/deactivate customer accounts | Must Have |
| FR-6.4 | System shall allow admins to view all transactions | Must Have |
| FR-6.5 | System shall allow admins to view and manage loan applications | Should Have |
| FR-6.6 | System shall allow admins to view and manage KYC submissions | Should Have |
| FR-6.7 | System shall display fraud alerts on admin dashboard | Could Have |
| FR-6.8 | System shall allow admins to view audit logs | Should Have |

### Notification Module

| Req ID | Requirement | Priority |
|--------|-------------|----------|
| FR-7.1 | System shall send welcome email after successful registration | Should Have |
| FR-7.2 | System shall send transaction confirmation emails | Should Have |
| FR-7.3 | System shall send loan status update emails | Should Have |
| FR-7.4 | System shall log all email communications | Should Have |

### Audit and Logging Module

| Req ID | Requirement | Priority |
|--------|-------------|----------|
| FR-8.1 | System shall log all user login/logout activities | Must Have |
| FR-8.2 | System shall log all transactions with user and IP address | Must Have |
| FR-8.3 | System shall log all admin actions | Must Have |
| FR-8.4 | System shall log KYC and loan application submissions | Should Have |
| FR-8.5 | System shall detect suspicious activities (>10 transactions/day) | Could Have |

## 3.4 Non-Functional Requirements

Non-functional requirements define how the system should perform and the quality attributes it should possess.

### Performance Requirements

| Req ID | Requirement | Description |
|--------|-------------|-------------|
| NFR-1.1 | Response Time | Page load time should be under 2 seconds for normal operations |
| NFR-1.2 | Transaction Processing | Financial transactions should complete within 3 seconds |
| NFR-1.3 | Concurrent Users | System should support at least 100 concurrent users |
| NFR-1.4 | Database Queries | Database queries should execute within 1 second |
| NFR-1.5 | Session Management | Session data should be retrieved within 100 milliseconds |

### Security Requirements

| Req ID | Requirement | Description |
|--------|-------------|-------------|
| NFR-2.1 | Password Security | Passwords must be hashed using Werkzeug's scrypt algorithm |
| NFR-2.2 | Session Security | Sessions must expire after 30 minutes of inactivity |
| NFR-2.3 | SQL Injection Prevention | All database queries must use parameterized statements |
| NFR-2.4 | HTTPS | All communications must use HTTPS in production |
| NFR-2.5 | Access Control | Role-based access control must be enforced on all routes |
| NFR-2.6 | Audit Trail | All critical actions must be logged with user and timestamp |

### Reliability Requirements

| Req ID | Requirement | Description |
|--------|-------------|-------------|
| NFR-3.1 | Availability | System should have 99% uptime during business hours |
| NFR-3.2 | Data Integrity | All transactions must follow ACID properties |
| NFR-3.3 | Error Handling | System should handle errors gracefully without data loss |
| NFR-3.4 | Backup | Database should be backed up daily |
| NFR-3.5 | Recovery | System should recover from failures within 1 hour |

### Usability Requirements

| Req ID | Requirement | Description |
|--------|-------------|-------------|
| NFR-4.1 | User Interface | Interface should be intuitive and easy to navigate |
| NFR-4.2 | Responsiveness | UI should be responsive and work on different screen sizes |
| NFR-4.3 | Error Messages | Error messages should be clear and actionable |
| NFR-4.4 | Help Text | Forms should include helpful labels and placeholders |
| NFR-4.5 | Accessibility | Interface should follow basic accessibility guidelines |

### Maintainability Requirements

| Req ID | Requirement | Description |
|--------|-------------|-------------|
| NFR-5.1 | Code Structure | Code should follow MVC pattern with clear separation of concerns |
| NFR-5.2 | Documentation | Code should include comments and documentation |
| NFR-5.3 | Modularity | System should be modular with reusable components |
| NFR-5.4 | Version Control | Code should be maintained in version control system |
| NFR-5.5 | Testing | Critical functions should have test cases |

### Scalability Requirements

| Req ID | Requirement | Description |
|--------|-------------|-------------|
| NFR-6.1 | Database Scalability | Database should handle at least 10,000 transactions |
| NFR-6.2 | User Scalability | System should support growth to 1,000 users |
| NFR-6.3 | Feature Extensibility | New features should be addable without major refactoring |
| NFR-6.4 | API Design | System should be designed to support future API development |

### Compatibility Requirements

| Req ID | Requirement | Description |
|--------|-------------|-------------|
| NFR-7.1 | Browser Support | System should work on Chrome, Firefox, Safari, and Edge |
| NFR-7.2 | Operating System | System should run on Windows, Linux, and macOS |
| NFR-7.3 | Database Version | System should work with MySQL 5.7 or higher |
| NFR-7.4 | Python Version | System should work with Python 3.8 or higher |

The comprehensive requirements analysis ensures that the Banking Management System is built with clear objectives, well-defined functionality, and appropriate quality attributes. These requirements serve as the foundation for system design and implementation phases.

---


# CHAPTER 4: SYSTEM DESIGN

## 4.1 System Architecture

The Banking Management System follows a three-tier architecture that separates the presentation layer, business logic layer, and data layer. This architectural pattern provides modularity, maintainability, and scalability.

### Three-Tier Architecture

**Presentation Layer (Frontend):**
- Handles user interface and user interactions
- Built with HTML5, TailwindCSS, and JavaScript
- Uses Jinja2 templating engine for dynamic content
- Provides responsive design for different screen sizes
- Communicates with the application layer through HTTP requests

**Application Layer (Backend):**
- Implements business logic and application workflows
- Built with Flask (Python web framework)
- Handles authentication and authorization
- Processes user requests and validates inputs
- Manages sessions and security
- Coordinates between presentation and data layers

**Data Layer (Database):**
- Stores all persistent data
- MySQL relational database management system
- Implements data integrity constraints
- Handles concurrent access through transactions
- Provides data security through access controls

### System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Customer   │  │    Admin     │  │    Auth      │      │
│  │  Interface   │  │  Interface   │  │  Interface   │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│         HTML Templates + TailwindCSS + JavaScript            │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTP/HTTPS
┌─────────────────────────────────────────────────────────────┐
│                   APPLICATION LAYER                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              Flask Application                        │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐          │   │
│  │  │  Routes  │  │Middleware│  │  Utils   │          │   │
│  │  └──────────┘  └──────────┘  └──────────┘          │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐          │   │
│  │  │  Models  │  │Validators│  │ Security │          │   │
│  │  └──────────┘  └──────────┘  └──────────┘          │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↕ SQL Queries
┌─────────────────────────────────────────────────────────────┐
│                      DATA LAYER                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              MySQL Database                           │   │
│  │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐        │   │
│  │  │ Users  │ │Accounts│ │Transact│ │ Loans  │        │   │
│  │  └────────┘ └────────┘ └────────┘ └────────┘        │   │
│  │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐        │   │
│  │  │  KYC   │ │ Audit  │ │ Notify │ │ Comm   │        │   │
│  │  └────────┘ └────────┘ └────────┘ └────────┘        │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

**Figure 4.1: System Architecture Diagram**
*[Placeholder for detailed architecture diagram showing all components and their interactions]*

### MVC Pattern Implementation

The system implements the Model-View-Controller (MVC) design pattern:

**Models:** Represent data structures and database operations. Each model corresponds to a database table and provides methods for CRUD operations.

**Views:** HTML templates that present data to users. Jinja2 templating engine is used to dynamically generate HTML based on data from controllers.

**Controllers:** Flask routes that handle user requests, process business logic, interact with models, and return appropriate views.

### Component Description

**Authentication Module:**
- Handles user registration with email OTP verification
- Manages user login and session creation
- Implements password hashing and verification
- Provides logout functionality

**Customer Module:**
- Displays customer dashboard with account summary
- Shows recent transactions and account balance
- Provides access to transaction and loan features
- Displays KYC status

**Transaction Module:**
- Processes deposits, withdrawals, and transfers
- Validates transaction limits and balance
- Implements ACID transactions for transfers
- Records all transactions in database

**Loan Module:**
- Handles loan application submissions
- Displays loan status to customers
- Provides admin interface for loan approval/rejection
- Credits approved loan amounts to accounts

**KYC Module:**
- Accepts KYC document details from customers
- Stores KYC information for admin review
- Provides admin interface for KYC verification
- Updates KYC status

**Admin Module:**
- Provides comprehensive dashboard with statistics
- Manages customer accounts and status
- Reviews and approves/rejects KYC and loans
- Monitors transactions and audit logs
- Displays fraud alerts

**Notification Module:**
- Sends email notifications for various events
- Logs all communications in database
- Provides templates for different notification types

**Audit Module:**
- Logs all critical system activities
- Records user actions with timestamps and IP addresses
- Provides audit trail for compliance
- Detects suspicious activities

## 4.2 Database Design

The database design follows normalization principles to ensure data integrity, minimize redundancy, and optimize query performance.

### Database Design Principles

**Normalization:** The database is normalized to Third Normal Form (3NF) to eliminate data redundancy and ensure data integrity.

**Referential Integrity:** Foreign key constraints are used to maintain relationships between tables and prevent orphaned records.

**Indexing:** Appropriate indexes are created on frequently queried columns to improve performance.

**Data Types:** Appropriate data types are chosen for each column to optimize storage and ensure data validity.

**Constraints:** NOT NULL, UNIQUE, and CHECK constraints are used to enforce business rules at the database level.

### Normalization Analysis

**First Normal Form (1NF):**
- All tables have primary keys
- All columns contain atomic values
- No repeating groups or arrays

**Second Normal Form (2NF):**
- All non-key attributes are fully dependent on the primary key
- No partial dependencies exist

**Third Normal Form (3NF):**
- No transitive dependencies exist
- All non-key attributes depend only on the primary key

### Database Relationships

**One-to-One Relationships:**
- Users ↔ Accounts: Each user has one account
- Users ↔ KYC: Each user has one KYC record

**One-to-Many Relationships:**
- Users → Transactions: One user can have many transactions
- Users → Loans: One user can have many loan applications
- Users → Audit Logs: One user can have many audit log entries
- Users → Notifications: One user can have many notifications
- Accounts → Transactions: One account can have many transactions

### Data Integrity Constraints

**Primary Keys:** Ensure each record is uniquely identifiable
**Foreign Keys:** Maintain referential integrity between related tables
**Unique Constraints:** Prevent duplicate values in specific columns (e.g., email, account_number)
**NOT NULL Constraints:** Ensure required fields always have values
**Default Values:** Provide default values for optional fields
**ON DELETE CASCADE:** Automatically delete related records when parent is deleted
**ON DELETE SET NULL:** Set foreign key to NULL when parent is deleted

## 4.3 Entity Relationship Diagram

The ER diagram illustrates the entities in the system and their relationships.

### Entities and Attributes

**USERS**
- user_id (PK)
- email (UNIQUE)
- password
- full_name
- phone
- role (customer/admin)
- status (active/inactive/suspended)
- email_verified
- created_at
- updated_at

**ACCOUNTS**
- account_id (PK)
- user_id (FK)
- account_number (UNIQUE)
- account_type (savings/current/fixed)
- balance
- status (active/inactive/frozen)
- created_at
- updated_at

**TRANSACTIONS**
- transaction_id (PK)
- account_id (FK)
- transaction_type (deposit/withdrawal/transfer)
- amount
- description
- reference_account
- created_at

**LOANS**
- loan_id (PK)
- user_id (FK)
- loan_type (personal/home/car/education/business)
- amount
- duration_months
- purpose
- status (pending/approved/rejected/disbursed)
- admin_notes
- created_at
- updated_at

**KYC**
- kyc_id (PK)
- user_id (FK, UNIQUE)
- aadhaar_number
- pan_number
- status (pending/approved/rejected)
- submitted_at
- updated_at

**AUDIT_LOGS**
- log_id (PK)
- user_id (FK)
- action
- details
- ip_address
- created_at

**NOTIFICATIONS**
- notification_id (PK)
- user_id (FK)
- type (credit/debit/loan/transfer/account_creation/kyc/other)
- title
- message
- email_sent
- read_status
- created_at

**COMMUNICATION_LOGS**
- log_id (PK)
- user_id (FK)
- recipient_email
- type (email)
- subject
- message
- status (pending/sent/failed)
- error_message
- sent_at
- created_at

### ER Diagram

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│    USERS    │1       1│  ACCOUNTS   │1       *│TRANSACTIONS │
│─────────────│─────────│─────────────│─────────│─────────────│
│ user_id (PK)│         │account_id(PK)│         │transaction_id│
│ email       │         │ user_id (FK)│         │account_id(FK)│
│ password    │         │account_number│         │ type        │
│ full_name   │         │account_type │         │ amount      │
│ phone       │         │ balance     │         │ description │
│ role        │         │ status      │         │ reference   │
│ status      │         │ created_at  │         │ created_at  │
│email_verified│        └─────────────┘         └─────────────┘
│ created_at  │
│ updated_at  │
└─────────────┘
      │1                      
      │                 ┌─────────────┐
      │                *│    LOANS    │
      │─────────────────│─────────────│
      │                 │ loan_id (PK)│
      │                 │ user_id (FK)│
      │                 │ loan_type   │
      │                 │ amount      │
      │                 │ duration    │
      │                 │ purpose     │
      │                 │ status      │
      │                 │ admin_notes │
      │                 │ created_at  │
      │                 │ updated_at  │
      │                 └─────────────┘
      │1
      │                 ┌─────────────┐
      │                1│     KYC     │
      │─────────────────│─────────────│
      │                 │ kyc_id (PK) │
      │                 │ user_id (FK)│
      │                 │ aadhaar_no  │
      │                 │ pan_number  │
      │                 │ status      │
      │                 │submitted_at │
      │                 │ updated_at  │
      │                 └─────────────┘
      │1
      │                 ┌─────────────┐
      │                *│ AUDIT_LOGS  │
      │─────────────────│─────────────│
      │                 │ log_id (PK) │
      │                 │ user_id (FK)│
      │                 │ action      │
      │                 │ details     │
      │                 │ ip_address  │
      │                 │ created_at  │
      │                 └─────────────┘
      │1
      │                 ┌─────────────┐
      │                *│NOTIFICATIONS│
      │─────────────────│─────────────│
      │                 │notif_id (PK)│
      │                 │ user_id (FK)│
      │                 │ type        │
      │                 │ title       │
      │                 │ message     │
      │                 │ email_sent  │
      │                 │ read_status │
      │                 │ created_at  │
      │                 └─────────────┘
      │1
      │                 ┌─────────────┐
      │                *│COMMUNICATION│
      │─────────────────│    LOGS     │
                        │─────────────│
                        │ log_id (PK) │
                        │ user_id (FK)│
                        │recipient_email│
                        │ type        │
                        │ subject     │
                        │ message     │
                        │ status      │
                        │error_message│
                        │ sent_at     │
                        │ created_at  │
                        └─────────────┘
```

**Figure 4.3: Entity Relationship Diagram**
*[Placeholder for detailed ER diagram with proper notation and cardinality]*

## 4.4 Schema Design

The database schema defines the structure of each table with detailed column specifications.

### Table 4.1: Users Table Structure

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| user_id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each user |
| email | VARCHAR(255) | UNIQUE, NOT NULL | User's email address |
| password | VARCHAR(255) | NOT NULL | Hashed password |
| full_name | VARCHAR(255) | NOT NULL | User's full name |
| phone | VARCHAR(15) | NOT NULL | Contact phone number |
| role | ENUM | DEFAULT 'customer' | User role (customer/admin) |
| status | ENUM | DEFAULT 'active' | Account status (active/inactive/suspended) |
| email_verified | BOOLEAN | DEFAULT FALSE | Email verification status |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Account creation timestamp |
| updated_at | TIMESTAMP | ON UPDATE CURRENT_TIMESTAMP | Last update timestamp |

**Indexes:** idx_email, idx_role

### Table 4.2: Accounts Table Structure

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| account_id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each account |
| user_id | INT | FOREIGN KEY, NOT NULL | Reference to users table |
| account_number | VARCHAR(20) | UNIQUE, NOT NULL | 12-digit account number |
| account_type | ENUM | DEFAULT 'savings' | Account type (savings/current/fixed) |
| balance | DECIMAL(15,2) | DEFAULT 0.00 | Current account balance |
| status | ENUM | DEFAULT 'active' | Account status (active/inactive/frozen) |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Account creation timestamp |
| updated_at | TIMESTAMP | ON UPDATE CURRENT_TIMESTAMP | Last update timestamp |

**Indexes:** idx_user_id, idx_account_number
**Foreign Keys:** user_id REFERENCES users(user_id) ON DELETE CASCADE

### Table 4.3: Transactions Table Structure

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| transaction_id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each transaction |
| account_id | INT | FOREIGN KEY, NOT NULL | Reference to accounts table |
| transaction_type | ENUM | NOT NULL | Type (deposit/withdrawal/transfer) |
| amount | DECIMAL(15,2) | NOT NULL | Transaction amount |
| description | TEXT | NULL | Transaction description |
| reference_account | VARCHAR(20) | NULL | Reference account for transfers |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Transaction timestamp |

**Indexes:** idx_account_id, idx_transaction_type, idx_created_at
**Foreign Keys:** account_id REFERENCES accounts(account_id) ON DELETE CASCADE

### Table 4.4: Loans Table Structure

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| loan_id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each loan |
| user_id | INT | FOREIGN KEY, NOT NULL | Reference to users table |
| loan_type | ENUM | NOT NULL | Type (personal/home/car/education/business) |
| amount | DECIMAL(15,2) | NOT NULL | Loan amount requested |
| duration_months | INT | NOT NULL | Loan duration in months |
| purpose | TEXT | NULL | Purpose of loan |
| status | ENUM | DEFAULT 'pending' | Status (pending/approved/rejected/disbursed) |
| admin_notes | TEXT | NULL | Admin comments |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Application timestamp |
| updated_at | TIMESTAMP | ON UPDATE CURRENT_TIMESTAMP | Last update timestamp |

**Indexes:** idx_user_id, idx_status
**Foreign Keys:** user_id REFERENCES users(user_id) ON DELETE CASCADE

### Additional Tables

**KYC Table:** Stores customer KYC verification details
**Audit Logs Table:** Records all system activities for compliance
**Notifications Table:** Stores user notifications
**Communication Logs Table:** Logs all email communications


## 4.5 Use Case Diagram

Use case diagrams illustrate the interactions between actors (users) and the system, showing what functionality is available to each type of user.

### Actors

**Customer:** A registered u