# NextGen ID – Smart Student Card System

A Smart Student ID Card and Campus Management prototype developed as a Final Year Project.

NextGen ID explores the use of digital student identity management, student card creation, administrative interfaces, and RFID-based identification.

## Project Overview

The project aims to provide a centralized interface for managing student identity information and student ID cards.

## Key Features

- Student registration and profile management interfaces
- Digital student ID card creation and display
- Printable student ID cards
- Administrative dashboard and management pages
- Student activity and card management interfaces
- RFID card identification integration prototype
- Theme and interface customization

## Technology Stack

**Frontend**
- HTML5
- CSS3
- JavaScript
- Tailwind CSS

**Hardware Integration**
- Arduino Uno
- RFID reader integration
- Serial communication

**RFID Interface**
- Python
- Flask
- PySerial
- Flask-CORS

## Project Structure

```text
NextGenID/
├── Frontend/
│   ├── Landing Page.html
│   ├── Main admin dashboard.html
│   ├── Main login page.html
│   └── rfid_server.py
├── Backend/
│   ├── index.html
│   ├── students.html
│   └── style.css
├── Test/
│   └── platformio.ini
├── README.md
└── rfid_server.py
```

*Note: This is an abbreviated overview of the current repository structure.*

## Demo and Technical Limitations

NextGen ID is an academic prototype.

- The administrative login uses a demonstration-only, client-side authentication mechanism.
- Browser localStorage is used for student data and interface state.
- The RFID integration uses a local Flask service to receive RFID identifiers through serial communication.
- The project has not been presented as a production-ready or institutionally deployed system.

Real-world deployment would require secure server-side authentication, centralized data storage, access controls, and appropriate data protection measures.

## Project Status

Academic project prototype. Documentation, code organization, and technical improvements are ongoing.

## Repository

[View NextGen ID on GitHub](https://github.com/muhammadbinabdullahsiddiqui/NextGenID)
