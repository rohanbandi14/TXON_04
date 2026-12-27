

\# TXON\_04 - AI Assistant with Basic Utilities



\## Project Overview



This project is an interactive AI-powered chatbot developed using Python, Streamlit, and Groq AI.



It combines rule-based utility functions with an AI-powered conversational assistant.



The chatbot can perform mathematical calculations, provide simulated weather information for multiple cities, and answer general questions while maintaining conversational context.



\## Features



\### 1. Calculator

\- Supports addition, subtraction, multiplication, and division.

\- Supports modulus and exponentiation.

\- Uses safe expression evaluation.

\- Handles invalid calculations and division by zero.



\### 2. Weather Lookup

\- Provides simulated weather information.

\- Supports 27 cities across different countries.

\- Includes cities such as Hyderabad, Siddipet, Chicago, Tokyo, London, New York, and Dubai.

\- Clearly identifies weather information as simulated, not live data.



\### 3. AI Chat Assistant

\- Powered by Groq AI.

\- Answers general questions.

\- Maintains conversational context using recent chat history.

\- Provides friendly conversational responses.



\### 4. Streamlit Interface

\- Interactive chat interface.

\- Displays conversation history.

\- Shows which utility or AI service handled each response.

\- Includes utility status information.



\## Technologies Used



\- Python

\- Streamlit

\- Groq API

\- Python AST

\- python-dotenv



\## Project Structure



TXON\_04/

|

|-- app.py

|-- assistant.py

|-- utilities.py

|-- requirements.txt

|-- README.md

|-- .gitignore

|-- .env



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd TXON\_04

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the environment



Windows:



```cmd

venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Configure the API key



Create a `.env` file in the project directory.



Add your Groq API key:



```env

GROQ\_API\_KEY=your\_groq\_api\_key\_here

```



Never upload your actual API key to GitHub.



\### 6. Run the application



```bash

streamlit run app.py

```



\## Example Interactions



| User Input | Expected Function |

|---|---|

| Calculate 25 \* 4 | Calculator |

| Weather in Hyderabad | Weather Lookup |

| Weather in Chicago | Weather Lookup |

| Weather in Tokyo | Weather Lookup |

| How are you? | Groq AI |

| What is my name? | Groq AI with conversation history |



\## Important Note



The weather utility uses predefined simulated data for demonstration purposes. It does not provide real-time weather forecasts.



\## Internship Task



\*\*Program:\*\* TXON Internship Program 2026



\*\*Task:\*\* TXON\_04 - Rule-Based AI Assistant with Basic Utilities



\*\*Developer:\*\* Rohan Bandi



