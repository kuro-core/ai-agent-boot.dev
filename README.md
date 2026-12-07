# WELCOME TO MY LLM >:3 <img src="https://emojis.slackmojis.com/emojis/images/1536351075/4594/blob-wave.gif" width="30"/>


## What is this project?
its an LLM that can answer your questions And see, read, run and even write files and code :3 !! (not local-LLM btw, you use an api)
note: if you're nerd enough you can add your own function, turn it to funny chatbot or use it outside the calculator dir (beware of the last part!)

## Setup
1. install uv (https://docs.astral.sh/uv/).
2. Clone the repo (yeah im not telling you XD)
3. install dependencies(navigate to the repo folder first!):

```bash
uv sync
```

4. create an .env file at the root of project with the api of OpenRouter(https://openrouter.ai/) and here is an example:

```
OPENROUTER_API_KEY = your-api-key 
```
Now you did set it up! 

## Usage:
here's an example:
```bash
uv run main.py "Whats up buddy" --verbose
```
verbose flag (--verbose) is optional btw

## Purpose of the repo
im learning backend currently and im reviewing and practicing FP(functional programming) via this repo with boot.dev


## notes
- this LLM can run and overwrite files, Beware of ur usage
- Only have access  to `./calculator` dir

Enjoy ^^!
