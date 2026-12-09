AI Agent Course - Command Cheat Sheet
1. Navigation
    Current Folder
        cd
    Move To Project
        cd C:\Users\Gowtham Sai\AI-Agent-Course
    List Files
        dir
2. Python
    Run Python File
        python file.py
    Example:
        python first_ai.py
        python chatbot_v2.py
    Check Python Version
        python --version
    Install Package
        pip install package_name
    Example:
        pip install openai
        pip install streamlit
    Show Installed Package
        pip show openai
        pip show streamlit
    List Installed Packages
        pip list
3. Environment Variables
    Verify API Key
        echo %OPENAI_API_KEY%
    Create Environment Variable
        setx OPENAI_API_KEY "YOUR_API_KEY"
4. Streamlit
    Run Streamlit App
        streamlit run filename.py
    Example:
        streamlit run web_chatbot_v2.py
    Stop Streamlit
        Inside terminal:
            CTRL + C
5. Git
    Check Git Version
        git --version
    Initialize Repository
        git init
    Check Status
        git status
    View History
        git log
    Add All Files
        git add .
    Add Single File
        git add filename.py
    Commit Changes
        git commit -m "message"
    Example:
        git commit -m "Add chatbot v2"
    View Remote
        git remote -v
    Push To GitHub
        git push origin main
    Pull Latest Changes
        git pull
    Check Current Branch    
        git branch
6. GitHub Setup (One Time)
    Configure Username
        git config --global user.name "USERNAME"
    Configure Email
        git config --global user.email "your-email@example.com"
    Verify Configuration
        git config --global --list
7. VS Code
    Open Current Folder
        code .
    Open Specific File
        code filename.py
    Example:
        code chatbot_v2.py
8. Notes
    Create Folder
        mkdir notes
    Create File
        type nul > notes\Day11.md
9. AI Application Template
    Run AI Program
        python first_ai.py
    Run Stateful Chatbot
        python chatbot_v2.py
    Run Stateful Web Chatbot
        streamlit run web_chatbot_v2.py
10. Emergency Debugging
See Current Directory
cd
Check Files
dir
Check Git Status
git status
Verify API Key Exists
echo %OPENAI_API_KEY%
Verify OpenAI SDK
pip show openai
Verify Streamlit
pip show streamlit
Daily Workflow
Start Learning
cd C:\Users\Gowtham Sai\AI-Agent-Course
code .
Run Project
streamlit run web_chatbot_v2.py
Save Progress
git add .
git commit -m "Day 11 progress"
git push origin main
Golden Rule
Build ↓ Test ↓ Commit ↓ Push

Every Day.