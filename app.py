from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os
from dotenv import load_dotenv
import pypdf

load_dotenv()

llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"), model="gpt-4o", temperature=0.5)

prompt = PromptTemplate(
    input_variables=["resume_text", "job_title", "company"],
    template= """
    You are an expert carrer coach and writer.
    Write a professional, personalized cover letter for this role:

    "Job title" : {job_title}
    "Company" : {company}

    Use the following resume information:
    {resume_text}

    Keep the tone formal but friendly. Hightlight relevenat experience and enthusiasm for the role.

    """
)
parser = StrOutputParser()

chain = prompt | llm | parser

st.title("Cover Letter Generator")

uploaded_file = st.file_uploader("Upload your resume (PDF or txt) : ", type=["pdf", "txt"])
job_title = st.text_input("Job Title (eg. Software engineer)")
company = st.text_input("Compay name (optional)")

if st.button("Genarate Cover Letter"):
    if not uploaded_file or not job_title:
        st.warning("Plaese upload your resume and enter the job title")
    else:
        if uploaded_file.name.endswith(".txt"):
            resume_text = uploaded_file.read().decode("utf8")
        elif uploaded_file.name.endswith(".pdf"):
            pdf_reader = pypdf.PdfReader(uploaded_file)
            resume_text = ""   
            for page in pdf_reader.pages:
                resume_text += page.extract_text()
        else:
            st.warning("Unsupported file type")
            resume_text = ""
        if resume_text:
            cover_letter = chain.invoke(
                {
                    "resume_text" : resume_text,
                    "job_title" : job_title,
                    "company" : company if company else "the company"
                }
            )   
            st.subheader("Generate Cover Letter")
            st.write(cover_letter)
