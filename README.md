🏛️ Delhi Unified Property Information Portal (UPIP)

A Unified Digital Platform for Delhi Property Information

<p align="center">
  <img src="https://img.shields.io/badge/Status-Live-brightgreen" />
  <img src="https://img.shields.io/badge/Frontend-React-blue" />
  <img src="https://img.shields.io/badge/Backend-FastAPI-green" />
  <img src="https://img.shields.io/badge/Database-SQLite-lightgrey" />
  <img src="https://img.shields.io/badge/Hosting-Embarko-purple" />
</p>

🌐 Live Application

Access the deployed application:

[https://upip-delhi-preethkmj.embarko.app/](https://upip-delhi-property-portal.embarko.app)

GitHub Repository:

https://github.com/preethamshaiva/Delhi-Unified-Property-Information-Portal

⸻

📌 About the Project

The Delhi Unified Property Information Portal (UPIP) is a centralized property information platform designed to simplify property verification and information retrieval across Delhi.

The platform demonstrates how property-related information from multiple independent systems can be consolidated into a unified interface.

Instead of searching different databases separately, users can search using property identifiers, registration numbers, Khasra/Khewat numbers, or property addresses.

The system generates a consolidated property report containing ownership information, encumbrances, verification status and source information.

Note: This project is a hackathon demonstration prototype. All property records, owners, addresses and institutional records are fictional demonstration data. It does not connect to or retrieve information from actual government databases.

✨ Key Features

* Unified Property Search
* Property Ownership Information
* Encumbrance Detection
* Property Verification Status
* Canonical Unified Property ID (UPID)
* Entity Resolution and Confidence Scoring
* Role-Based Authentication
* PDF Report Generation
* Government Official Dashboard
* Audit Logging
* Manual Review Identification
* Source Availability Simulation

👥 User Roles

Role	Capabilities
Citizen	Search properties and view basic reports
Bank Officer	View complete reports, including financial encumbrances
Government Official	Access dashboard, audit logs and review queue

Demo Credentials

Password for all accounts: Demo@123

Username	Role
citizen_demo	Citizen
bank_demo	Bank Officer
official_demo	Government Official

🏗️ System Architecture

              USER
                |
                v
       REACT + VITE FRONTEND
                |
                v
           FASTAPI API
                |
                v
       PROPERTY ID RESOLVER
                |
                v
       ENTITY RESOLUTION
                |
                v
       INTEGRATION ADAPTERS
                |
       ---------------------
       |     |     |      |
      DORIS  DLRC CERSAI  MCA21
       |     |     |      |
       ---------------------
                |
                v
          SQLITE DATABASE
                |
                v
       CONSOLIDATED REPORT

All four integrations currently use simulated data sources.

🛠️ Technology Stack

Frontend

* React.js
* TypeScript
* Vite
* Tailwind CSS
* Lucide React

Backend

* Python
* FastAPI
* SQLAlchemy
* PyJWT
* ReportLab

Database

* SQLite

Deployment

* Embarko Cloud Hosting
* GitHub

⸻

🚀 Installation and Local Setup

Prerequisites

Install the following:

* Python 3.10+
* Node.js and npm
* Git
* VS Code

1. Clone the Repository

git clone https://github.com/preethamshaiva/Delhi-Unified-Property-Information-Portal.git
cd Delhi-Unified-Property-Information-Portal

2. Backend Setup

Open Terminal 1:

cd backend

Create a virtual environment:

python -m venv .venv

Activate it.

macOS/Linux:

source .venv/bin/activate

Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Initialize demonstration data:

python ../data/seed.py

Start the FastAPI server:

uvicorn main:app --reload --host 0.0.0.0 --port 8000

Backend:

http://localhost:8000

API Documentation:

http://localhost:8000/docs

3. Frontend Setup

Open Terminal 2:

cd frontend

Install dependencies:

npm install

Start the frontend:

npm run dev

Frontend:

http://localhost:5173

⸻

☁️ Deployment Using Embarko

UPIP uses two separate application components:

1. Frontend – React + Vite.
2. Backend – Python + FastAPI.

Embarko supports deploying these as separate applications.

Step 1: Prepare the GitHub Project

Clone the repository:

git clone https://github.com/preethamshaiva/Delhi-Unified-Property-Information-Portal.git

Open the project in VS Code.

Step 2: Deploy the Frontend

Open the frontend folder:

cd frontend

Deploy the frontend folder to Embarko using its deployment workflow.

The frontend should be built using:

npm install
npm run build

The generated production website is available in:

frontend/dist/

Embarko should receive the frontend project containing its package.json and source files, rather than only the dist folder.

Step 3: Deploy the Backend

Open another terminal:

cd backend

Deploy the backend folder separately.

Dependencies:

pip install -r requirements.txt

Application entry point:

main.py

ASGI application:

main:app

Production server command:

uvicorn main:app --host 0.0.0.0 --port $PORT

The backend must listen on the hosting platform’s assigned port.

Step 4: Configure Frontend and Backend

Configure the frontend API base URL to point to the deployed backend.

Also configure backend CORS to allow requests from the deployed frontend domain.

Do not use localhost API URLs in the production frontend.

Step 5: Verify Deployment

Check the following:

* Frontend loads successfully.
* Backend health endpoint responds.
* Login works.
* Property search works.
* Reports load correctly.
* PDF generation works.
* Dashboard loads for government officials.

Backend health endpoint:

/api/health

API documentation:

/docs

⸻

🔄 Updating the Application

Whenever you make changes:

1. Modify the source code.
2. Test the application locally.
3. Commit and push the changes to GitHub.
4. Redeploy the updated frontend or backend on Embarko.
5. Verify the live application.

GitHub and Embarko serve different purposes:

* GitHub stores and manages your source code.
* Embarko hosts and runs your deployed application.

⸻

🔐 Security and Disclaimer

This application is intended for educational and hackathon demonstration purposes.

* All records are fictional.
* No official government database is accessed.
* Demo credentials are publicly documented.
* Production deployment requires stronger authentication, secret management, authorization and database persistence.
* The generated reports are not legal ownership certificates.

⸻

👨‍💻 Developer

Preetham M

GitHub: https://github.com/preethamshaiva

Project: Delhi Unified Property Information Portal

Built for innovation, transparency and unified property information access.
