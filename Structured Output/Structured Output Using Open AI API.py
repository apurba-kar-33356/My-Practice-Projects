# Structured Output
# Upload a resume in PDF format and ask the model return JSON output
# Applicathion workflow -
# PDF --> pypdf extracts text --> Responses API --> JSON Schema --> Guaranteed Structured JSON

!pip install -q openai pypdf

import os
from google.colab import userdata
from google.colab import files
from openai import OpenAI
from pypdf import PdfReader
api_key = userdata.get("OPENAI_API_KEY")
client = OpenAI(api_key = api_key)

gpt_model = "gpt-4o-mini"

def take_user_input():
  
  # Upload PDF
  uploaded = files.upload()
  pdf_file = list(uploaded.keys())[0]

  # Extract text from PDF
  pdf_reader = PdfReader(pdf_file)
  pdf_text = ""

  for page in pdf_reader.pages:
    text = page.extract_text()
    if text:
      pdf_text += text + "\n"
  call_gpt_model(pdf_text)
  

# Call model to return strfuctured output
def call_gpt_model(input_text:str) ->str:
  response  = client.responses.create(
      model = gpt_model,
      input = [{
        "role"      : "system",
          "content" : (
              "You are an expert resume parser."
              "Extract the equested information only."
          )   
      },
      {
          "role"    : "user",
          "content" : input_text
      }
    ],
    text = {
        "format"     : {
            "type"   : "json_schema",
            "name"   :"resume_schema",
            "strict" : True,
            "schema" : {
                "type" : "object",
                "properties" : {
                    "name" : {
                        "type" : "string"
                    },
                    "email" : {
                        "type" : "string"
                    },
                    "phone" : {
                        "type" : "string"
                    },
                    "skills" : {
                        "type" : "array",
                        "items" : {
                            "type" : "string"
                        }
                    },
                    "experience_years" : {
                        "type" : "number"
                    },
                    "education" : {
                        "type" : "string"
                    },
                    "projects" : {
                        "type" : "array",
                        "items" : {
                            "type" : "string"
                        }
                    },
                    "certifications" : {
                        "type" : "array",
                        "items" : {
                            "type" : "string"
                        }
                    },
                    "interests" : {
                        "type" : "array",
                        "items" : {
                            "type" : "string"
                        }
                    }
                },
                "required" : [
                    "name",
                    "email",
                    "phone",
                    "skills",
                    "experience_years",
                    "education",
                    "projects",
                    "certifications",
                    "interests"
                ],
                "additionalProperties" : False
            }
        }
      }
    )
  
  print(response.output_text)

# Start the session
take_user_input()
      
  

