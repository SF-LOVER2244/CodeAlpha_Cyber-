# TASK 1: Basic Network Sniffer (Python)

## Objective
The objective of this task is to build a basic network sniffer using Python that captures live network packets and displays useful information such as source/destination IP addresses, protocol type, and payload data.

This task helps in understanding:
- How data flows through a network
- Packet structures
- Basic networking protocols like TCP, UDP, ICMP, ARP, etc.


## 1. Tools and Technologies Used
   Programming Language:Python 3
   Library Used: Scapy
   Operating System: Linux (virtualbox Kali Linux)
   Protocols Observed: TCP, UDP, ICMP, ARP



## 2. Implementation Overview
A Python program was developed to:
   Capture packets from a selected network interface   
   Analyze packet headers
   Extract packet details
   Display key information in readable format


## 3. Features of the Network Sniffer
   Captures live network packets  
   Displays Source IP and Destination IP  
   Identifies protocol type (TCP/UDP/ICMP)  
   Displays port numbers for TCP/UDP packets  
   Extracts and prints payload (when available)  
   Supports packet filtering (optional)


## 4. Code Explanation (Working)
The sniffer captures packets using Scapy's `sniff()` function.

Key packet fields displayed:
- Source IP
- Destination IP
- Protocol
- Source Port / Destination Port
- Payload Data


#TASK 2:  Phishing Awareness Training 
● Create a presentation or online module focused on phishing attacks. 
● Explain how to recognize phishing emails and fake websites. 
● Educate about social engineering tactics used by attackers. 
● Provide best practices and tips to avoid falling victim. 
● Include real-world examples and interactive quizzes for better engagement. 

this is done in provided PPT model u can review it



# TASK 3: Secure Coding Review Report

## Objective
This task focuses on performing a secure coding review of an application to identify security vulnerabilities, validate findings using static analysis tools/manual inspection, and recommend remediation steps to improve code security.


## 1. Selected Programming Language and Application
   Programming Language: Python  
   Framework: Flask  
   Application Audited: Simple Login     Authentication Web Application  
   Database Used:  SQLite  
   Files Audited: app.py

The application performs user login by accepting a username and password and validating them against stored database values.
 

## 2. Code Review (Manual Inspection)
A manual code review was performed to identify security vulnerabilities by checking:
- Input handling
- Authentication logic
- SQL query construction
- Database interaction

## qVulnerable Code Snippet
  python
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
cursor.execute(query)