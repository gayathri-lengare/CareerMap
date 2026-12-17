# CareerMap – College Recommendation & Automated QA Suite

A full-stack engineering college recommendation web application built with **Python (Flask)**, **SQLite**, and **Bootstrap 5**, paired with an automated **REST API and UI testing suite** using **Pytest**, **Requests**, and **Selenium WebDriver**.

## Key Features
* **Smart College Recommendation Engine:** Filters and recommends Maharashtra engineering institutes across **CSE, IT, ENTC, Mechanical, and Civil** branches based on student percentile/marks.
* **Student Authentication & History Tracking:** Supports student registration, login, and persistent search history stored in **SQLite**.
* **Responsive Dashboard UI:** Interactive two-column frontend built with **Bootstrap 5** and asynchronous `fetch()` JSON API integration.
* **Automated QA Testing Suite:**
  * **API Automation (`Pytest` + `Requests`):** Tests positive scenarios, negative/missing inputs (`400 Bad Request`), and data-driven parameterized test cases across multiple branches.
  * **UI Automation (`Selenium`):** Automates end-to-end browser form submission and result verification.

## Tech Stack
* **Backend:** Python 3, Flask
* **Database:** SQLite3
* **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
* **Testing & Automation:** Pytest, Requests, Selenium

## Project Structure
```text
CareerMap/
├── templates/
│   └── dashboard.html      # Bootstrap UI for marks input, results & history
├── tests/
│   ├── test_api.py         # Pytest & Requests REST API test suite
│   └── test_ui.py          # Selenium end-to-end browser test
├── app.py                  # Flask server & REST API endpoints
├── database.py             # SQLite table schema & database helper
├── requirements.txt        # Python dependencies
├── .gitignore              # Ignores __pycache__, .pytest_cache, *.db
└── README.md               # Project documentation
```

## How to Run Locally
1. **Clone the repository and install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Start the Flask server:**
   ```bash
   python app.py
   ```
3. **Open in browser:** Visit `http://127.0.0.1:5000`

## How to Run Automated Tests
With `python app.py` running in one terminal, open a second terminal and run:
```bash
pytest -v
```
