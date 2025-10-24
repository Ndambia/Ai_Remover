# ✍️ AI Text Humanizer

A powerful Python tool with a beautiful Streamlit web interface that transforms AI-generated text into natural, human-like writing. Bypass AI detectors by adding natural variations, contractions, and stylistic imperfections that make text sound genuinely human.

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Streamlit](https://img.shields.io/badge/streamlit-1.28%2B-red)

## 🌟 Features

### Core Capabilities
- **Smart Contractions** - Automatically adds natural contractions (can't, don't, it's)
- **AI Filler Removal** - Removes formal transitions like "furthermore", "moreover", "consequently"
- **Synonym Replacement** - Intelligently swaps words with contextually appropriate alternatives
- **Sentence Variety** - Combines short sentences and varies structure
- **Casual Expressions** - Adds natural starters like "Look,", "Actually,", "Honestly,"
- **Natural Imperfections** - Removes Oxford commas, adds em dashes for emphasis
- **Protected Technical Terms** - Preserves important technical vocabulary

### Web Interface
- **Split-View Design** - Side-by-side comparison of original and humanized text
- **Live Statistics** - Real-time word count, sentence count, and character count
- **Modification Tracking** - See exactly what changes were made
- **Three Aggressiveness Levels** - Light (15%), Medium (25%), Heavy (40%)
- **One-Click Download** - Export your humanized text instantly
- **Example Text Loader** - Quick demo with sample AI-generated content

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Install

```bash
# Clone the repository
git clone https://github.com/yourusername/ai-text-humanizer.git
cd ai-text-humanizer

# Install required packages
pip install streamlit nltk

# Run the web app
streamlit run app.py
```

### Manual Installation

```bash
# Install dependencies individually
pip install streamlit>=1.28.0
pip install nltk>=3.8.0

# Download NLTK data (automatic on first run, but can be done manually)
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('averaged_perceptron_tagger_eng'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

## 🚀 Usage

### Web Interface (Recommended)

1. **Start the app:**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** to `http://localhost:8501`

3. **Paste your AI-generated text** in the left panel

4. **Select aggressiveness level** in the sidebar:
   - **Light**: Minimal changes (15%) - Best for formal content
   - **Medium**: Balanced changes (25%) - Recommended for most uses
   - **Heavy**: Maximum changes (40%) - Best for casual content

5. **Click "Humanize Text"** and view results instantly

6. **Download or reprocess** as needed

### Command-Line Interface

```bash
# Run the original CLI version
python ai_detection_remover.py

# Choose from:
# 1. Quick Mode - Paste text and get results
# 2. Example Mode - See before/after demonstration
# 3. File Mode - Process text from a file
```

### Python API

```python
from ai_detection_remover import AIDetectionRemover

# Initialize the humanizer
remover = AIDetectionRemover()

# Humanize text
ai_text = """
Artificial intelligence is revolutionizing various domains.
Furthermore, it demonstrates remarkable capabilities in NLP.
"""

humanized = remover.humanize(ai_text, aggressiveness="medium")
print(humanized)

# Batch process multiple texts
texts = [text1, text2, text3]
results = remover.batch_humanize(texts, aggressiveness="light")
```

## 📊 How It Works

The tool applies six transformation steps to make text more human-like:

1. **Filler Reduction** - Removes formal transitions and replaces with casual alternatives
2. **Contraction Addition** - Converts formal phrases to natural contractions
3. **Synonym Replacement** - Swaps words based on aggressiveness level
4. **Sentence Variety** - Combines short sentences and adds varied starters
5. **Imperfection Addition** - Adds stylistic variations (em dashes, removed Oxford commas)
6. **Formatting Cleanup** - Ensures proper spacing and punctuation

### Aggressiveness Levels

| Level | Synonym Rate | Best For | Use Case |
|-------|-------------|----------|----------|
| Light | 15% | Academic papers, formal reports | Minimal changes while maintaining formality |
| Medium | 25% | Blog posts, articles, emails | Balanced natural tone |
| Heavy | 40% | Social media, casual writing | Maximum humanization |

## 🎯 Example

### Before (AI-Generated)
```
Artificial intelligence is revolutionizing the way we approach problem-solving 
in various domains. Furthermore, it has demonstrated remarkable capabilities in 
natural language processing and understanding. Moreover, the technology continues 
to evolve at an unprecedented rate. Consequently, organizations are increasingly 
adopting AI solutions to enhance their operational efficiency. In conclusion, 
the future of AI holds tremendous potential for transforming industries.
```

### After (Humanized - Medium)
```
Artificial intelligence's revolutionizing how we tackle problem-solving across 
different domains. It's shown impressive abilities in natural language processing 
and comprehension. Plus the technology keeps evolving at an unprecedented pace, 
so organizations are progressively embracing AI solutions to boost their 
operational efficiency. The future of AI has enormous potential for transforming 
industries.
```

## 📈 Statistics Tracking

The tool tracks modifications in real-time:

- **Contractions Added** - Number of formal phrases converted to contractions
- **Fillers Removed** - Count of AI-typical transitions eliminated
- **Synonyms Replaced** - Words swapped with alternatives
- **Sentences Combined** - Short sentences merged for flow
- **Casual Starts Added** - Natural introductory phrases inserted

## ⚙️ Configuration

### Protected Words
Technical terms are automatically preserved. To add custom protected words:

```python
remover = AIDetectionRemover()
remover.protected_words.update(['blockchain', 'cryptocurrency', 'quantum'])
```

### Custom Contractions
Add your own contraction preferences:

```python
remover.contractions['must not'] = "mustn't"
remover.contractions['need not'] = "needn't"
```

## 🛠️ Advanced Features

### Batch Processing
Process multiple documents efficiently:

```python
import glob

# Get all text files
files = glob.glob('documents/*.txt')

for file_path in files:
    with open(file_path, 'r') as f:
        text = f.read()
    
    humanized = remover.humanize(text)
    
    # Save with new name
    output_path = file_path.replace('.txt', '_humanized.txt')
    with open(output_path, 'w') as f:
        f.write(humanized)
```

### Integration with Other Tools
Combine with other text processing libraries:

```python
# With TextBlob for sentiment preservation
from textblob import TextBlob

original_sentiment = TextBlob(ai_text).sentiment.polarity
humanized = remover.humanize(ai_text)
new_sentiment = TextBlob(humanized).sentiment.polarity

print(f"Sentiment preserved: {abs(original_sentiment - new_sentiment) < 0.1}")
```

## 🔧 Troubleshooting

### NLTK Download Issues
If NLTK data fails to download automatically:

```python
import nltk
import ssl

# Bypass SSL verification if needed
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('wordnet')
```

### Streamlit Port Already in Use
```bash
# Use a different port
streamlit run app.py --server.port 8502
```

### Memory Issues with Large Texts
For very large documents (>50,000 words):

```python
# Process in chunks
def process_large_text(text, chunk_size=10000):
    words = text.split()
    chunks = [' '.join(words[i:i+chunk_size]) 
              for i in range(0, len(words), chunk_size)]
    
    results = remover.batch_humanize(chunks)
    return ' '.join(results)
```

## 📝 Best Practices

1. **Review Output** - Always review humanized text for accuracy and context
2. **Multiple Passes** - Run 2-3 times with different random seeds for variety
3. **Preserve Intent** - Ensure the meaning hasn't changed after humanization
4. **Context Matters** - Use appropriate aggressiveness for your audience
5. **Backup Originals** - Keep original text before processing

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Setup
```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/

# Format code
black app.py ai_detection_remover.py
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is designed to help improve writing quality by making text more natural and human-like. It should be used ethically and responsibly:

- **Educational purposes** - Learning about writing style and variation
- **Content improvement** - Enhancing readability of AI-assisted drafts
- **Writing assistance** - Helping non-native speakers sound more natural

**Please note:**
- Always review and fact-check AI-generated content
- Ensure compliance with your institution's or organization's AI usage policies
- Use responsibly and ethically
- The tool does not guarantee bypassing all AI detection systems

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/) for the web interface
- Uses [NLTK](https://www.nltk.org/) for natural language processing
- Inspired by the need for more natural AI-generated text

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/ai-text-humanizer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/ai-text-humanizer/discussions)
- **Email**: your.email@example.com

## 🗺️ Roadmap

- [ ] Add sentiment preservation controls
- [ ] Support for multiple languages
- [ ] Chrome extension for browser integration
- [ ] API endpoint for integration with other tools
- [ ] Advanced statistics dashboard
- [ ] Custom style profiles (academic, casual, professional)
- [ ] Undo/redo functionality
- [ ] A/B testing different aggressiveness levels

---

Made with ❤️ by [Your Name]

**Star ⭐ this repo if you find it helpful!**