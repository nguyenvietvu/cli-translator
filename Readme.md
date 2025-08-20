# CLI Translator Utility

A simple CLI assistant for MacOS that converts natural language instructions into valid Zsh commands using OpenAI.

## Features

- Converts plain text instructions into Zsh commands.
- Integrates with Zsh for seamless command line usage.
- Powered by OpenAI's GPT models.

## Setup

### 1. Clone or Download the Repository

```sh
git clone <your-repo-url>
cd cli_translator
```

### 2. Install Python Dependencies

Make sure you have Python 3 installed. Then install required packages:

```sh
pip install openai python-dotenv
```

### 3. Configure Your OpenAI API Key

Copy `.env_example` to `.env` and add your OpenAI API key:

```sh
cp .env_example .env
```

Edit `.env` and replace `YOUR_OPENAI_KEY` with your actual key:

```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 4. Add the Zsh Function

Copy the contents of `.zshrc_example` into your `.zshrc` file:

```sh
cat .zshrc_example >> ~/.zshrc
```

Or manually add the function to your `~/.zshrc`.

### 5. Update the Python Script Path

In `.zshrc_example`, ensure the path to `translator.py` matches its location on your system. For example:

```sh
output=$(python3 ~/Desktop/cli_translator/translator.py "$text")
```

### 6. Reload Zsh Configuration

```sh
source ~/.zshrc
```

## Usage

- Type `@` followed by your natural language instruction in the terminal.
- Press `Enter` (`^M`).
- The utility will replace your input with the corresponding Zsh command.

**Example:**

```
@list all files in the current directory
```

Will be replaced with:

```
ls
```

## Files

- [`translator.py`](translator.py): Main Python script for translation.
- [`.env_example`](.env_example): Example environment file for API key.
- [`.zshrc_example`](.zshrc_example): Example Zsh function for integration.

## License

MIT