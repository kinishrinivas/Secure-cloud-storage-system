"""
AI Document Summarizer Module
==============================
Extracts text from PDF files and generates AI summaries using Google Gemini.
"""

import os
from PyPDF2 import PdfReader
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini AI
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    print("✅ Gemini AI configured")
else:
    print("⚠️ GEMINI_API_KEY not found in .env file")


def extract_text_from_pdf(filepath, max_pages=3):
    """
    Extract text from PDF file (first few pages only for efficiency).
    
    Args:
        filepath (str): Path to PDF file
        max_pages (int): Maximum number of pages to read (default: 3)
        
    Returns:
        str: Extracted text or empty string if failed
    """
    try:
        reader = PdfReader(filepath)
        text = ""
        
        # Read first few pages only
        pages_to_read = min(len(reader.pages), max_pages)
        
        for i in range(pages_to_read):
            page = reader.pages[i]
            text += page.extract_text() + "\n"
        
        # Limit text length (Gemini has token limits)
        if len(text) > 5000:
            text = text[:5000]
        
        return text.strip()
    
    except Exception as e:
        print(f"❌ PDF text extraction error: {e}")
        return ""


def generate_summary(text, max_sentences=2):
    """
    Generate AI summary of text using Google Gemini.
    
    Args:
        text (str): Text to summarize
        max_sentences (int): Maximum sentences in summary
        
    Returns:
        str: Generated summary or error message
    """
    if not GEMINI_API_KEY:
        return "AI summarization not configured (missing API key)"
    
    if not text or len(text.strip()) < 50:
        return "Document too short to summarize"
    
    try:
        # Use Gemini 2.5 Flash (stable version)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = f"""Summarize this document in {max_sentences} clear sentences. 
Focus on what the document is about and its main purpose.
Keep it concise and professional.

Document text:
{text}

Summary:"""
        
        response = model.generate_content(prompt)
        summary = response.text.strip()
        
        # Clean up the summary
        if summary:
            # Remove any quotes or extra formatting
            summary = summary.replace('"', '').replace("'", "").strip()
            return summary
        else:
            return "Unable to generate summary"
    
    except Exception as e:
        print(f"❌ AI summarization error: {e}")
        return f"Summarization failed: {str(e)}"


def summarize_pdf(filepath):
    """
    Complete workflow: Extract text from PDF and generate summary.
    
    Args:
        filepath (str): Path to PDF file
        
    Returns:
        str: AI-generated summary
    """
    print(f"📄 Extracting text from PDF: {os.path.basename(filepath)}")
    
    # Step 1: Extract text
    text = extract_text_from_pdf(filepath, max_pages=3)
    
    if not text:
        return "Unable to extract text from PDF"
    
    print(f"✅ Extracted {len(text)} characters from PDF")
    
    # Step 2: Generate summary
    print("🤖 Generating AI summary...")
    summary = generate_summary(text, max_sentences=2)
    
    print(f"✅ Summary generated: {summary}")
    return summary


def summarize_text_file(filepath):
    """
    Generate summary for plain text files.
    
    Args:
        filepath (str): Path to text file
        
    Returns:
        str: AI-generated summary
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read(5000)  # Read first 5000 chars
        
        if not text:
            return "Empty file"
        
        print("🤖 Generating AI summary for text file...")
        summary = generate_summary(text, max_sentences=2)
        return summary
    
    except Exception as e:
        print(f"❌ Text file read error: {e}")
        return "Unable to read text file"


def get_document_summary(filepath, filename):
    """
    Smart function that determines file type and generates appropriate summary.
    
    Args:
        filepath (str): Path to file
        filename (str): Original filename
        
    Returns:
        str: AI-generated summary or fallback message
    """
    # Check if summarization is available
    if not GEMINI_API_KEY:
        return None  # Return None to skip summarization
    
    file_ext = filename.lower().split('.')[-1] if '.' in filename else ''
    
    try:
        if file_ext == 'pdf':
            return summarize_pdf(filepath)
        elif file_ext in ['txt', 'md', 'log']:
            return summarize_text_file(filepath)
        else:
            # For other file types, don't generate summary
            return None
    
    except Exception as e:
        print(f"❌ Summary generation error: {e}")
        return None


# Test function
if __name__ == "__main__":
    print("=" * 60)
    print("AI Document Summarizer - Test Mode")
    print("=" * 60)
    
    if not GEMINI_API_KEY:
        print("\n❌ Error: GEMINI_API_KEY not found in .env file")
        print("\n📝 To use this feature:")
        print("1. Get free API key from: https://makersuite.google.com/app/apikey")
        print("2. Add to .env file: GEMINI_API_KEY=your_key_here")
    else:
        print("\n✅ Gemini AI is configured and ready!")
        print("\nTest the summarizer by running:")
        print("  python backend/ai_summarizer.py path/to/your/file.pdf")
