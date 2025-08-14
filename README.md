# Medical Expert System

This project is a medical expert system built using Flask. It allows users to input their symptoms and receive potential diagnoses based on predefined rules.

## Project Structure

```
medical-expert-system
├── app
│   ├── __init__.py
│   ├── routes.py
│   ├── expert_system.py
│   └── templates
│       └── index.html
├── tests
│   └── test_expert_system.py
├── requirements.txt
├── run.py
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd medical-expert-system
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. **Install the required dependencies:**
   ```
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application:**
   ```
   python run.py
   ```

2. **Access the application:**
   Open your web browser and go to `http://127.0.0.1:5000`.

3. **Input Symptoms:**
   Use the interface to input your symptoms and receive a potential diagnosis.

## Testing

To run the tests for the expert system logic, execute the following command:
```
python -m unittest discover -s tests
```

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.