# Cookie Clicker Automation (Selenium)

A demonstration project in Python using **Selenium WebDriver** to automate the game  
[Cookie Clicker](https://ozh.github.io/cookieclicker/).

The script automatically:
- selects English,
- clicks on the main cookie,
- monitors the number of cookies,
- purchases available upgrades when possible.

The project also includes simple unit tests for auxiliary logic.

---

## Requirements
- Python 3.9+
- Google Chrome
- Selenium
- ChromeDriver (compatible with Chrome version)

---

## Installation

### 1. Cloning the repository
```bash
git clone https://github.com/TWOJ_LOGIN/app_cookie_clicker_automation.git
cd app_cookie_clicker_automation
```
### 2. Installing dependencies
```
pip install selenium
```

---

## ChromeDriver (important)

The project does not include chromedriver.exe in the repository.

How to download ChromeDriver:

Check your Chrome browser version
chrome://settings/help

Go to:
https://googlechromelabs.github.io/chrome-for-testing/

Download the ChromeDriver that matches your version of Chrome

Unzip the chromedriver.exe file

Place it in the same folder as the file:
```cookie_clicker_automation.py```

---

## Running the project
```python cookie_clicker_automation.py```


After running, Chrome will open and the script will start automating the game.

---

## Unit tests

The project includes simple tests of auxiliary logic.

### Running tests:

```python import_unittest_cookie_clicker.py```

---

## Notes

This project is educational/demonstrative in nature.

The main loop runs infinitely (while True).

To end the program, close your browser or interrupt the process (Ctrl+C).


