# CST1510_CW2

````
# Global COVID-19 Data Explorer

Interactive web application that fetches live global COVID-19 statistics, stores them in a local SQLite database and lets authenticated users search, read, manage and query the dataset with an AI assistant. This is designed for student, researchers and public health analysts who want a self sufficient and clean dashboard to explore pandemic metrics.

**Data:** Live COVID-19 statistics from [Disease.sh Open Disease Data API](https://disease.sh)

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |
````