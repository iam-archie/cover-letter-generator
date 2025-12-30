# 📝 Cover Letter Generator

An AI-powered Cover Letter Generator that creates personalized, professional cover letters from your resume. Built with **LangChain LCEL** and **Streamlit**.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/LangChain-LCEL-green.svg" alt="LangChain">
  <img src="https://img.shields.io/badge/Streamlit-1.28+-red.svg" alt="Streamlit">
  <img src="https://img.shields.io/badge/OpenAI-GPT--4o-purple.svg" alt="OpenAI">
</p>

---

## ✨ Features

- 📄 Upload resume (PDF or TXT format)
- 🎯 Personalized cover letters based on your experience
- 💼 Customize for specific job title & company
- 📥 Download generated cover letter
- ⚡ Built with LangChain LCEL (modern approach)
- 🎨 Clean Streamlit UI

---

## 🎯 Use Cases

- 💼 Job applications
- 🏢 Company-specific cover letters
- 🔄 Quick customization for multiple roles
- 📧 Professional email applications
- 🎓 Internship applications

---

## 🆕 LangChain LCEL

This project uses **LCEL (LangChain Expression Language)** - the modern way to build LLM chains:

```python
# LCEL Chain - Simple pipe syntax
chain = prompt | llm | parser

# Flow: Resume + Job Info → Prompt → LLM → Parser → Cover Letter
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | LangChain (LCEL) |
| LLM | OpenAI GPT-4o |
| UI | Streamlit |
| PDF Parser | PyPDF |
| Language | Python 3.9+ |

---

## 📦 Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/cover-letter-generator.git
cd cover-letter-generator

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env and add your OpenAI API key
```

---

## ⚙️ Configuration

Create a `.env` file:

```env
OPENAI_API_KEY=sk-your-api-key-here
```

---

## 🚀 Usage

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Steps:
1. 📄 Upload your resume (PDF or TXT)
2. 💼 Enter the job title
3. 🏢 Enter company name (optional)
4. 🚀 Click "Generate Cover Letter"
5. 📥 Download your personalized cover letter

---

## 📝 Example

### Input:
```
Resume: John_Doe_Resume.pdf
Job Title: Senior Azure Cloud Engineer
Company: Bootlabs
```

### Output:
```
Dear Hiring Manager,

I am writing to express my strong interest in the Senior Azure 
Cloud Engineer position at Bootlabs. With over 5 years of 
experience in cloud infrastructure and Azure services, I am 
confident in my ability to contribute to your team's success.

In my current role at XYZ Company, I have:
• Designed and implemented Azure cloud solutions...
• Managed infrastructure using Terraform and ARM templates...
• Reduced cloud costs by 30% through optimization...

I am excited about the opportunity to bring my expertise to 
Bootlabs and help drive your cloud initiatives forward.

Thank you for considering my application. I look forward to 
discussing how I can contribute to your team.

Best regards,
John Doe
```

---

## 📁 Project Structure

```
cover-letter-generator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Dependencies
├── .env.example        # Environment template
├── .gitignore          # Git ignore file
└── README.md           # This file
```

---

## 📸 Screenshot

```
┌─────────────────────────────────────────┐
│  📝 Cover Letter Generator              │
├─────────────────────────────────────────┤
│                                         │
│  Upload your resume (PDF or txt):       │
│  ┌─────────────────────────────────┐    │
│  │ 📄 resume.pdf         [Browse]  │    │
│  └─────────────────────────────────┘    │
│                                         │
│  Job Title (e.g., Software Engineer):   │
│  ┌─────────────────────────────────┐    │
│  │ Azure Cloud Engineer            │    │
│  └─────────────────────────────────┘    │
│                                         │
│  Company name (optional):               │
│  ┌─────────────────────────────────┐    │
│  │ Bootlabs                        │    │
│  └─────────────────────────────────┘    │
│                                         │
│  [Generate Cover Letter]                │
│                                         │
│  ✅ Generated Cover Letter:             │
│  ┌─────────────────────────────────┐    │
│  │ Dear Hiring Manager,            │    │
│  │                                 │    │
│  │ I am writing to express my...   │    │
│  └─────────────────────────────────┘    │
│                                         │
│  [📥 Download Cover Letter]             │
└─────────────────────────────────────────┘
```

---

## 🔑 Key Concepts

### PromptTemplate
```python
prompt = PromptTemplate(
    input_variables=["resume_text", "job_title", "company"],
    template="""
    You are an expert career coach and writer.
    Write a professional cover letter for:
    Job Title: {job_title}
    Company: {company}
    Resume: {resume_text}
    """
)
```

### PDF Text Extraction
```python
import pypdf

pdf_reader = pypdf.PdfReader(uploaded_file)
resume_text = ""
for page in pdf_reader.pages:
    resume_text += page.extract_text()
```

### LCEL Chain
```python
chain = prompt | llm | parser
cover_letter = chain.invoke({
    "resume_text": resume_text,
    "job_title": job_title,
    "company": company
})
```

---

## 📋 Requirements

```
streamlit>=1.28.0
langchain>=0.1.0
langchain-core>=0.1.0
langchain-openai>=0.0.5
python-dotenv>=1.0.0
openai>=1.0.0
pypdf>=3.0.0
```

---

## 🔧 Common Issues

### Issue: "Unsupported file type"
```
✅ Only PDF and TXT files are supported
✅ Make sure file extension is .pdf or .txt
```

### Issue: Empty cover letter
```
✅ Check if PDF has extractable text (not scanned image)
✅ Try converting to TXT if PDF doesn't work
```

---

## 💡 Tips for Better Results

1. **Use a detailed resume** - More info = better cover letter
2. **Be specific with job title** - "Senior Azure Engineer" > "Engineer"
3. **Include company name** - Personalizes the letter
4. **Update resume format** - Text-based PDFs work best

---

## 📚 Learning Resources

- [LangChain LCEL Docs](https://python.langchain.com/docs/concepts/lcel/)
- [Streamlit File Upload](https://docs.streamlit.io/library/api-reference/widgets/st.file_uploader)
- [PyPDF Documentation](https://pypdf.readthedocs.io/)

---

## 👨‍💻 Author

**Sathish**  

---

## 📄 License

MIT License

---

## ⭐ Show Your Support

If you found this helpful, give it a ⭐!
