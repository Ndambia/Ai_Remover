#!/usr/bin/env python3
"""
AI Detection Remover - Streamlit Web App
-----------------------------------------
A web-based tool to humanize AI-generated text with an intuitive interface.

Installation:
pip install streamlit nltk textstat
"""

import streamlit as st
import re
import random
from typing import List, Dict
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.tag import pos_tag
from nltk.corpus import wordnet

# Page configuration
st.set_page_config(
    page_title="AI Text Humanizer",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1.5rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
    }
    .stat-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        border-left: 4px solid #667eea;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    .stTextArea textarea {
        font-family: 'Courier New', monospace;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def download_nltk_data():
    """Download required NLTK packages with caching."""
    required_packages = [
        ('tokenizers/punkt_tab', 'punkt_tab'),
        ('taggers/averaged_perceptron_tagger_eng', 'averaged_perceptron_tagger_eng'),
        ('corpora/wordnet', 'wordnet'),
        ('corpora/omw-1.4', 'omw-1.4')
    ]
    
    for path, package in required_packages:
        try:
            nltk.data.find(path)
        except LookupError:
            try:
                nltk.download(package, quiet=True)
            except:
                if package == 'averaged_perceptron_tagger_eng':
                    nltk.download('averaged_perceptron_tagger', quiet=True)


class AIDetectionRemover:
    """Enhanced version with better synonym selection and variety."""
    
    def __init__(self):
        download_nltk_data()
        
        self.contractions = {
            "do not": "don't", "does not": "doesn't", "did not": "didn't",
            "is not": "isn't", "are not": "aren't", "was not": "wasn't",
            "were not": "weren't", "have not": "haven't", "has not": "hasn't",
            "had not": "hadn't", "will not": "won't", "would not": "wouldn't",
            "should not": "shouldn't", "could not": "couldn't", "cannot": "can't",
            "it is": "it's", "that is": "that's", "what is": "what's",
            "who is": "who's", "where is": "where's", "I am": "I'm", 
            "you are": "you're", "we are": "we're", "they are": "they're",
            "I have": "I've", "you have": "you've", "we have": "we've",
            "I will": "I'll", "you will": "you'll", "he is": "he's",
            "she is": "she's", "there is": "there's"
        }
        
        self.ai_fillers = [
            "furthermore", "moreover", "additionally", "consequently",
            "therefore", "thus", "hence", "accordingly", "subsequently",
            "in conclusion", "to sum up", "ultimately", "nevertheless",
            "nonetheless", "indeed", "notably", "particularly", "essentially",
            "specifically", "fundamentally", "primarily"
        ]
        
        self.human_transitions = [
            "actually", "honestly", "basically", "anyway", "so",
            "well", "you know", "I mean", "plus", "also",
            "though", "but", "and", "or", "really"
        ]
        
        self.casual_starters = [
            "Look,", "Listen,", "So,", "Well,", "Actually,", 
            "Honestly,", "To be fair,", "In reality,", "Truth is,",
            "Here's the thing,", "You know what,"
        ]
        
        self.protected_words = set([
            "algorithm", "data", "system", "process", "function",
            "method", "implementation", "parameter", "variable",
            "code", "software", "hardware", "network", "database",
            "api", "interface", "protocol", "server", "client"
        ])
        
        # Track modifications for statistics
        self.stats = {
            "contractions_added": 0,
            "fillers_removed": 0,
            "synonyms_replaced": 0,
            "sentences_combined": 0,
            "casual_starts_added": 0
        }
    
    def reset_stats(self):
        """Reset modification statistics."""
        for key in self.stats:
            self.stats[key] = 0
    
    def get_synonyms(self, word: str, pos: str) -> List[str]:
        """Enhanced synonym selection with better filtering."""
        if word.lower() in self.protected_words or len(word) < 4:
            return []
        
        synonyms = set()
        
        pos_map = {
            'NN': wordnet.NOUN, 'NNS': wordnet.NOUN, 'NNP': wordnet.NOUN, 'NNPS': wordnet.NOUN,
            'VB': wordnet.VERB, 'VBD': wordnet.VERB, 'VBG': wordnet.VERB, 'VBN': wordnet.VERB,
            'VBP': wordnet.VERB, 'VBZ': wordnet.VERB,
            'JJ': wordnet.ADJ, 'JJR': wordnet.ADJ, 'JJS': wordnet.ADJ,
            'RB': wordnet.ADV, 'RBR': wordnet.ADV, 'RBS': wordnet.ADV
        }
        
        wordnet_pos = pos_map.get(pos[:2])
        if not wordnet_pos:
            return []
        
        try:
            for syn in wordnet.synsets(word, pos=wordnet_pos):
                for lemma in syn.lemmas():
                    synonym = lemma.name().replace('_', ' ')
                    # Better filtering: similar length, common words
                    if (synonym.lower() != word.lower() and 
                        len(synonym.split()) == 1 and
                        abs(len(synonym) - len(word)) <= 3):
                        synonyms.add(synonym)
        except Exception:
            return []
        
        return list(synonyms)[:4]
    
    def add_contractions(self, text: str) -> str:
        """Add contractions with statistics tracking."""
        original = text
        for full, contracted in self.contractions.items():
            pattern = re.compile(r'\b' + re.escape(full) + r'\b', re.IGNORECASE)
            if random.random() < 0.7:
                text = pattern.sub(contracted, text)
        
        # Count changes
        if text != original:
            self.stats["contractions_added"] += 1
        return text
    
    def reduce_ai_fillers(self, text: str) -> str:
        """Remove AI filler words with statistics."""
        for filler in self.ai_fillers:
            pattern = re.compile(r'\b' + re.escape(filler) + r'\b,?\s*', re.IGNORECASE)
            matches = pattern.findall(text)
            
            if matches and random.random() < 0.75:
                self.stats["fillers_removed"] += 1
                if random.random() < 0.5:
                    replacement = random.choice(self.human_transitions) + " "
                    text = pattern.sub(replacement, text, count=1)
                else:
                    text = pattern.sub("", text, count=1)
        
        return text
    
    def add_sentence_variety(self, sentences: List[str]) -> List[str]:
        """Enhanced sentence variety with better combinations."""
        varied_sentences = []
        skip_next = False
        
        for i, sentence in enumerate(sentences):
            if skip_next:
                skip_next = False
                continue
            
            if not sentence.strip():
                continue
            
            # Combine short sentences
            if (i < len(sentences) - 1 and 
                len(sentence.split()) < 12 and 
                len(sentences[i + 1].split()) < 12 and
                random.random() < 0.3):
                
                connectors = [", and", ", but", ", so", " and", " —", ";"]
                connector = random.choice(connectors)
                next_sent = sentences[i + 1].strip()
                
                if next_sent:
                    combined = sentence.rstrip('.!?') + connector + " " + next_sent[0].lower() + next_sent[1:]
                    varied_sentences.append(combined)
                    skip_next = True
                    self.stats["sentences_combined"] += 1
                else:
                    varied_sentences.append(sentence)
            else:
                # Add casual starters
                if random.random() < 0.12 and i > 0 and i < len(sentences) - 1:
                    starter = random.choice(self.casual_starters)
                    sentence = starter + " " + sentence[0].lower() + sentence[1:]
                    self.stats["casual_starts_added"] += 1
                
                varied_sentences.append(sentence)
        
        return varied_sentences
    
    def replace_with_synonyms(self, text: str, replacement_rate: float = 0.25) -> str:
        """Enhanced synonym replacement with better context awareness."""
        sentences = sent_tokenize(text)
        new_sentences = []
        
        for sentence in sentences:
            try:
                words = word_tokenize(sentence)
                pos_tags = pos_tag(words)
                new_words = []
                
                for word, pos in pos_tags:
                    if (pos.startswith(('NN', 'VB', 'JJ', 'RB')) and 
                        random.random() < replacement_rate and
                        len(word) > 3 and
                        word.isalpha()):
                        
                        synonyms = self.get_synonyms(word, pos)
                        if synonyms:
                            new_word = random.choice(synonyms)
                            if word[0].isupper():
                                new_word = new_word.capitalize()
                            new_words.append(new_word)
                            self.stats["synonyms_replaced"] += 1
                        else:
                            new_words.append(word)
                    else:
                        new_words.append(word)
                
                # Reconstruct sentence
                new_sentence = ""
                for i, word in enumerate(new_words):
                    if word in '.,;:!?)]}':
                        new_sentence += word
                    elif word in '([{':
                        if i > 0:
                            new_sentence += " "
                        new_sentence += word
                    elif i == 0:
                        new_sentence += word
                    else:
                        new_sentence += " " + word
                
                new_sentences.append(new_sentence)
            except Exception:
                new_sentences.append(sentence)
        
        return " ".join(new_sentences)
    
    def add_minor_imperfections(self, text: str) -> str:
        """Add natural imperfections and style variations."""
        # Remove Oxford comma occasionally
        if random.random() < 0.3:
            text = re.sub(r',(\s+and\s+\w+\s*[.!?])', r'\1', text)
        
        # Add emphasis with dashes
        sentences = sent_tokenize(text)
        new_sentences = []
        
        for sentence in sentences:
            if random.random() < 0.15 and ',' in sentence:
                parts = sentence.split(',', 1)
                if len(parts) == 2:
                    sentence = parts[0] + ' —' + parts[1]
            new_sentences.append(sentence)
        
        return " ".join(new_sentences)
    
    def humanize(self, text: str, aggressiveness: str = "medium") -> str:
        """Main humanization method with statistics."""
        if not text or not text.strip():
            return text
        
        self.reset_stats()
        
        rates = {
            "light": 0.15,
            "medium": 0.25,
            "heavy": 0.40
        }
        replacement_rate = rates.get(aggressiveness, 0.25)
        
        # Apply transformations
        text = self.reduce_ai_fillers(text)
        text = self.add_contractions(text)
        text = self.replace_with_synonyms(text, replacement_rate)
        
        sentences = sent_tokenize(text)
        sentences = self.add_sentence_variety(sentences)
        text = " ".join(sentences)
        
        text = self.add_minor_imperfections(text)
        
        # Clean up formatting
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'\s+([.,;:!?])', r'\1', text)
        text = re.sub(r'\(\s+', '(', text)
        text = re.sub(r'\s+\)', ')', text)
        text = text.strip()
        
        return text


def calculate_text_stats(text: str) -> Dict:
    """Calculate various text statistics."""
    if not text:
        return {}
    
    sentences = sent_tokenize(text)
    words = word_tokenize(text)
    word_list = [w for w in words if w.isalnum()]
    
    return {
        "characters": len(text),
        "words": len(word_list),
        "sentences": len(sentences),
        "avg_sentence_length": round(len(word_list) / len(sentences), 1) if sentences else 0,
        "paragraphs": len([p for p in text.split('\n') if p.strip()])
    }


def main():
    # Header
    st.markdown("""
        <div class="main-header">
            <h1>✍️ AI Text Humanizer</h1>
            <p>Transform AI-generated text into natural, human-like writing</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    if 'remover' not in st.session_state:
        st.session_state.remover = AIDetectionRemover()
    if 'humanized_text' not in st.session_state:
        st.session_state.humanized_text = ""
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        aggressiveness = st.select_slider(
            "Modification Level",
            options=["light", "medium", "heavy"],
            value="medium",
            help="Light: 15% changes | Medium: 25% changes | Heavy: 40% changes"
        )
        
        st.markdown("---")
        
        st.subheader("📊 What This Tool Does")
        st.markdown("""
        - ✅ Adds natural contractions
        - ✅ Removes AI filler words
        - ✅ Varies sentence structure
        - ✅ Replaces words with synonyms
        - ✅ Adds casual expressions
        - ✅ Creates minor imperfections
        """)
        
        st.markdown("---")
        
        st.subheader("💡 Tips")
        st.markdown("""
        - Start with **medium** level
        - Use **light** for formal text
        - Use **heavy** for casual content
        - Run multiple times for variety
        """)
        
        st.markdown("---")
        
        # Example button
        if st.button("📝 Load Example Text", use_container_width=True):
            st.session_state.example_loaded = True
    
    # Main content
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📥 Original Text")
        
        # Load example if button clicked
        default_text = ""
        if st.session_state.get('example_loaded', False):
            default_text = """Artificial intelligence is revolutionizing the way we approach problem-solving in various domains. Furthermore, it has demonstrated remarkable capabilities in natural language processing and understanding. Moreover, the technology continues to evolve at an unprecedented rate. Consequently, organizations are increasingly adopting AI solutions to enhance their operational efficiency. In conclusion, the future of AI holds tremendous potential for transforming industries."""
            st.session_state.example_loaded = False
        
        input_text = st.text_area(
            "Paste your AI-generated text here:",
            value=default_text,
            height=400,
            placeholder="Enter or paste your AI-generated text here...",
            label_visibility="collapsed"
        )
        
        # Original text stats
        if input_text:
            original_stats = calculate_text_stats(input_text)
            st.markdown("**Original Text Statistics:**")
            stat_cols = st.columns(5)
            stat_cols[0].metric("Words", original_stats['words'])
            stat_cols[1].metric("Sentences", original_stats['sentences'])
            stat_cols[2].metric("Chars", original_stats['characters'])
            stat_cols[3].metric("Avg Length", original_stats['avg_sentence_length'])
            stat_cols[4].metric("Paragraphs", original_stats['paragraphs'])
    
    with col2:
        st.subheader("📤 Humanized Text")
        
        # Process button
        if st.button("🚀 Humanize Text", type="primary", use_container_width=True):
            if input_text:
                with st.spinner("Processing..."):
                    st.session_state.humanized_text = st.session_state.remover.humanize(
                        input_text, 
                        aggressiveness=aggressiveness
                    )
            else:
                st.warning("⚠️ Please enter some text first!")
        
        # Display humanized text
        if st.session_state.humanized_text:
            st.text_area(
                "Humanized output:",
                value=st.session_state.humanized_text,
                height=400,
                label_visibility="collapsed"
            )
            
            # Humanized text stats
            humanized_stats = calculate_text_stats(st.session_state.humanized_text)
            st.markdown("**Humanized Text Statistics:**")
            stat_cols = st.columns(5)
            stat_cols[0].metric("Words", humanized_stats['words'])
            stat_cols[1].metric("Sentences", humanized_stats['sentences'])
            stat_cols[2].metric("Chars", humanized_stats['characters'])
            stat_cols[3].metric("Avg Length", humanized_stats['avg_sentence_length'])
            stat_cols[4].metric("Paragraphs", humanized_stats['paragraphs'])
            
            # Modification stats
            st.markdown("---")
            st.markdown("**Modifications Applied:**")
            mod_cols = st.columns(5)
            mod_cols[0].metric("Contractions", st.session_state.remover.stats['contractions_added'])
            mod_cols[1].metric("Fillers Removed", st.session_state.remover.stats['fillers_removed'])
            mod_cols[2].metric("Synonyms", st.session_state.remover.stats['synonyms_replaced'])
            mod_cols[3].metric("Combined", st.session_state.remover.stats['sentences_combined'])
            mod_cols[4].metric("Casual Starts", st.session_state.remover.stats['casual_starts_added'])
            
            # Action buttons
            st.markdown("---")
            action_cols = st.columns(3)
            
            with action_cols[0]:
                if st.button("🔄 Process Again", use_container_width=True):
                    st.session_state.humanized_text = st.session_state.remover.humanize(
                        input_text, 
                        aggressiveness=aggressiveness
                    )
                    st.rerun()
            
            with action_cols[1]:
                st.download_button(
                    label="💾 Download",
                    data=st.session_state.humanized_text,
                    file_name="humanized_text.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            
            with action_cols[2]:
                if st.button("📋 Copy to Clipboard", use_container_width=True):
                    st.code(st.session_state.humanized_text, language=None)
                    st.success("✅ Text displayed above - use your browser's copy function")
        else:
            st.info("👆 Click 'Humanize Text' to process your input")
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #666; padding: 1rem;'>
            <p>💡 <strong>Pro Tip:</strong> For best results, review and edit the output to match your personal writing style.</p>
            <p style='font-size: 0.9em;'>Made with ❤️ using Streamlit | This tool helps bypass AI detection by making text more human-like</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()