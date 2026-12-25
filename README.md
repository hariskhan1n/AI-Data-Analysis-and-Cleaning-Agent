# AI Data Analysis and Cleaning Agent

An AI-powered data analysis and cleaning agent built with Python, LangGraph, and Groq. The application helps users inspect datasets, analyze data, identify quality issues, and generate intelligent cleaning plans.

## Features

- **Dataset Loading:** Load CSV and Excel files.
- **Data Inspection:** Examine dataset structure, columns, data types, and data quality.
- **Data Analysis:** Perform statistical analysis and answer data-related questions.
- **Data Cleaning:** Handle missing values, duplicates, and inconsistent text.
- **AI-Powered Cleaning Plans:** Generate cleaning recommendations using an LLM.
- **Human Approval:** Review cleaning plans before applying changes.
- **Data Visualization:** Generate visual representations of dataset insights.
- **LangGraph Workflow:** Organize processing into structured nodes.

## Technology Stack

- Python
- LangGraph
- LangChain
- Groq API
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure

```text
AI-Data-Analysis-and-Cleaning-Agent/
│
├── app/
│   ├── config.py
│   ├── state.py
│   ├── data_loader.py
│   ├── data_inspector.py
│   ├── data_analyzer.py
│   ├── data_cleaner.py
│   ├── visualizer.py
│   ├── nodes.py
│   └── graph.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_cleaner.py
│   ├── test_config.py
│   ├── test_graph.py
│   ├── test_inspector.py
│   ├── test_loader.py
│   └── test_visualization.py
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/hariskhan1n/AI-Data-Analysis-and-Cleaning-Agent.git
```

### 2. Navigate to the project

```bash
cd AI-Data-Analysis-and-Cleaning-Agent
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Get an API key from [Groq Console](https://console.groq.com/keys).

### 7. Run the application

```bash
python main.py
```

## Testing

Run the test suite:

```bash
pytest
```

## Workflow

1. Load a dataset.
2. Inspect its structure and data quality.
3. Ask questions about the dataset.
4. Analyze data and identify potential issues.
5. Generate an AI-powered cleaning plan.
6. Review and approve the proposed cleaning operations.
7. Apply cleaning operations and inspect the results.

## Developer

**Haris Khan**

GitHub: [@hariskhan1n](https://github.com/hariskhan1n)

---

*Built as a practical project in AI Engineering and Agentic AI.*