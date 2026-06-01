# Local LLM Chat App

A lightweight Streamlit web application for running local language models using Ollama and LangChain. Chat with powerful open-source LLMs without sending data to the cloud.

## Features

- 🎯 **Multiple Model Support** - Choose from 6 popular open-source models optimized for 16GB RAM
- 💬 **Interactive Chat Interface** - Clean, user-friendly chat UI built with Streamlit
- ⚙️ **Adjustable Parameters** - Control model temperature for creativity vs. focus
- 📊 **RAM Usage Estimates** - See estimated VRAM usage for each model
- 🔄 **Model Switching** - Seamlessly switch between models (auto-clears chat)
- 🧹 **Clear Chat History** - Quick button to reset conversation

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running on your system
- ~16GB RAM (models are sized to fit)

## Installation

### 1. Install Ollama

Download and install [Ollama](https://ollama.com/) for your operating system.

### 2. Clone and Setup Project

```bash
# Clone the repository
git clone <your-repo-url>
cd LocalLLM

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt
```

## Usage

### Start Ollama

Before running the app, ensure Ollama is running:
```bash
ollama serve
```

### Run the Application

```bash
streamlit run Final.py
```

The app will open in your browser at `http://localhost:8501`

### First Time Usage

When you send your first message, Ollama will automatically download the selected model (~2-5GB depending on choice). This may take a few minutes.

## Available Models

| Model | Size | RAM | Best For |
|-------|------|-----|----------|
| **llama3.2:3b** | 3B | ~3GB | All-rounder, best overall |
| **mistral:7b** | 7B | ~5GB | Reasoning and complex tasks |
| **gemma2:2b** | 2B | ~2GB | Quick responses, conversations |
| **phi3:mini** | 3B | ~3GB | Fast and efficient |
| **gemma3:4b** | 4B | ~3GB | Improved accuracy over gemma2 |
| **deepseek-r1:8b** | 8B | ~5GB | Largest model, best quality |

## Configuration

### Adjust Temperature

Use the sidebar slider to control model creativity:
- **Lower (0.0)**: More focused and consistent responses
- **Higher (1.0)**: More creative and varied responses
- **Default (0.7)**: Good balance

### Context Window

The app is configured with a 4096-token context window to optimize RAM usage while maintaining good conversation quality.

## System Requirements

- **Processor**: Multi-core CPU recommended (6+ threads for optimal performance)
- **RAM**: 16GB (8GB minimum for smaller models)
- **Storage**: 30GB+ for model downloads
- **Internet**: Required for initial model downloads

## Project Structure

```
LocalLLM/
├── Final.py              # Main Streamlit application
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── .gitignore           # Git ignore rules
└── .streamlit/          # Streamlit configuration (if needed)
```

## Troubleshooting

**Models not downloading?**
- Ensure Ollama is running: `ollama serve`
- Check internet connection
- Verify Ollama installation

**Out of memory errors?**
- Switch to a smaller model (gemma2:2b, phi3:mini)
- Close other applications
- Increase system swap/page file

**Slow responses?**
- Reduce `num_ctx` in the code to 2048 for faster inference
- Use a smaller model
- Check CPU/GPU utilization

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Future Enhancements

- [ ] Support for GPU acceleration
- [ ] Model fine-tuning interface
- [ ] Conversation history export
- [ ] Multi-user support with authentication
- [ ] Custom model selection
- [ ] Response regeneration
