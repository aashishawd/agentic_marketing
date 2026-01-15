# Agentic Marketing

Welcome to the Agentic Marketing project, powered by [crewAI](https://crewai.com). This template simplifies the setup of a multi-agent AI system, leveraging crewAI’s robust and adaptable framework. Our goal is to enhance collaboration among your agents on complex tasks, thereby maximizing their collective intelligence and capabilities.

## Installation

Ensure that Python version 3.10 to 3.13 is installed on your system. This project utilizes [Poetry](https://python-poetry.org/) for dependency management and package handling, providing a smooth setup and execution experience.

First, if you haven't already, install Poetry:

```bash
pip install poetry
```

Next, navigate to your project directory and install the dependencies:

1. First lock the dependencies and then install them:
   ```bash
   poetry lock
   ```

2. Then install the dependencies:
   ```bash
   poetry install
   ```

## Customizing

Add your `GOOGLE_API_KEY` into the `.env` file. You can get a key from [Google AI Studio](https://aistudio.google.com/).

- Modify `src/agentic_marketing/config/agents.yaml` to define your agents.
- Modify `src/agentic_marketing/config/tasks.yaml` to define your tasks.
- Modify `src/agentic_marketing/crew.py` to add your own logic and tools.
- Modify `src/agentic_marketing/main.py` to add custom inputs.

## Running the Project

To initiate the execution of tasks, run this command from the root directory:

```sh
poetry run agentic_marketing
```

This command initializes the agentic_marketing Crew and assigns tasks as specified.

For instance, running this will create a `report.md` file with research on LLMs.

## Understanding Your Crew

The agentic_marketing Crew comprises multiple AI agents, each with distinct roles, objectives, and tools.
These agents collaborate on a series of tasks, as defined in the `config/tasks.yaml` file, utilizing
their collective expertise to accomplish intricate goals. The `config/agents.yaml` file provides
an overview of the capabilities and configurations of each agent within your crew.
