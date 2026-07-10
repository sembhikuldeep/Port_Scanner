# Network Port Scanner

A simple and efficient Python-based Network Port Scanner developed to demonstrate the fundamentals of computer networking, socket programming, and cybersecurity. The application scans a specified IP address or hostname across a user-defined range of TCP ports to identify open ports and their associated services.

The scanner uses Python's built-in `socket` module for network communication and `threading` to improve scanning speed by checking multiple ports simultaneously. After completing the scan, it displays the results in the terminal and saves them to a text report for future reference.

## Features

* Scan any valid IP address or hostname
* Scan a custom range of TCP ports
* Detect open ports
* Display common service names (HTTP, SSH, FTP, etc.)
* Multithreaded scanning for improved performance
* Measure total scan time
* Automatically generate a scan report (`results.txt`)
* Simple command-line interface
* Beginner-friendly and easy to understand

## Technologies Used

* Python 3
* Socket Programming
* Threading
* File Handling
* Date & Time Module

## Learning Outcomes

This project demonstrates practical knowledge of:

* TCP/IP networking
* Port scanning techniques
* Python socket programming
* Multithreading
* Exception handling
* Report generation
* Basic cybersecurity concepts

## Disclaimer

This project is intended for educational purposes only. It should be used only on systems or networks that you own or have explicit permission to test.
