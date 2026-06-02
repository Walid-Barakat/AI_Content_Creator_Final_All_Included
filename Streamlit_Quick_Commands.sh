# Streamlit app beginner commands

# 1. Open project folder
cd ~/Projects/ai-content-creator-full-scope-rag-extras

# 2. Activate environment
source venv/bin/activate

# 3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install streamlit anthropic openai python-dotenv

# 4. Optional RAG extras
pip install chromadb sentence-transformers

# 5. Create environment file
cp .env.example .env

# 6. Run Streamlit
streamlit run app.py

# 7. Run notebook if needed
jupyter notebook Streamlit_App_Project_Demo.ipynb
