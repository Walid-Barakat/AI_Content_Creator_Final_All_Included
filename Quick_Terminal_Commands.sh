# Quick Terminal Commands

# 1. Go to project folder
cd ~/Projects/ai-content-creator-full-scope-rag-extras

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Optional RAG and Streamlit extras
pip install chromadb sentence-transformers streamlit

# 5. Configure environment
cp .env.example .env
# Then edit .env manually in VS Code

# 6. Run safe demo mode
python src/main.py --demo

# 7. Run Streamlit
streamlit run app.py
