# Weather with Whimsy

## Local Environment
### Environment Variables
From the root of your project, run the following to create your .env file with the required variables:

```bash
cp .env.example .env
```

You will need to replace those key values with API keys retrieved from the [Weather API]('https://home.openweathermap.org/') and from Duke's [AI Gateway]('https://dashboard.ai.duke.edu/api-keys').

### Install dependencies
Create your virtual environment with

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Once your virtual environment is avtivated, install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the app
Once your environment variables are set and your dependencies are installed, from the root of the project, you can run the app with
```bash
python3 main.py
```