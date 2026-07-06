import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mistune

# Initialize the API app
app = FastAPI(
    title="Markdown to JSON Parser API",
    description="A fast micro-service built entirely on mobile to parse Markdown into structured JSON.",
    version="1.0.0"
)

# Setup the markdown parser engine using Abstract Syntax Tree (AST) output
markdown_parser = mistune.create_markdown(renderer='ast')

# Define the structure of the incoming developer request
class MarkdownRequest(BaseModel):
    markdown_text: str

# Homepage view shown in the web browser
@app.get("/")
def read_root():
    return {
        "status": "online",
        "message": "Mobile-built Markdown Parser API is live and running!",
        "documentation": "/docs"
    }

# The core API endpoint developers will target
@app.post("/parse")
def parse_markdown(data: MarkdownRequest):
    # Validate that the input is not empty or just blank spaces
    if not data.markdown_text or not data.markdown_text.strip():
        raise HTTPException(status_code=400, detail="Markdown text cannot be empty.")
    
    try:
        # Parse raw markdown text into highly structured JSON tokens
        structured_json = markdown_parser(data.markdown_text)
        
        return {
            "status": "success",
            "data": structured_json
        }
    except Exception as e:
        # Fallback error handling if the parsing engine encounters an issue
        raise HTTPException(status_code=500, detail=f"Parsing error: {str(e)}")

# This block enables Pydroid 3 to host and run the server locally on your Android phone
if __name__ == "__main__":
    print("\n📱 Starting local server...")
    print("Open your mobile browser and go to: http://127.0.0.1:8000")
    print("To test the endpoints interactively, go to: http://127.0.0\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)
