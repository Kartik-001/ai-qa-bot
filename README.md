my first thought was to upload the assignment to chatGPT, asking it how can i do this the best possible way

note to me: later i'll ask it to format this file for me, for better readability

i choose "AI Q&A Bot" because i am interested in having an ai of my own for gathering information
and to get information i wanted to use the internet, so i can pull information in real time.

## Step 1: First Run Attempt

I wrote the initial version of the AI Q&A Bot using `openai.ChatCompletion.create()`.  
When I ran the program, I got this error:
🤖 Welcome to the AI Q&A Bot!
Type 'exit' to quit.

You: hi, tell me about you
Traceback (most recent call last):
  File "g:\My Drive\assignment\ai-qa-bot\app.py", line 29, in <module>
    main()
    ~~~~^^
  File "g:\My Drive\assignment\ai-qa-bot\app.py", line 25, in main
    answer = ask_question(user_input)
  File "g:\My Drive\assignment\ai-qa-bot\app.py", line 10, in ask_question
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",   # Free tier available
        messages=[{"role": "user", "content": question}]
    )
  File "C:\Users\Asus\AppData\Local\Programs\Python\Python313\Lib\site-packages\openai\lib\_old_api.py", line 39, in __call__
    raise APIRemovedInV1(symbol=self._symbol)
openai.lib._old_api.APIRemovedInV1:

You tried to access openai.ChatCompletion, but this is no longer supported in openai>=1.0.0 - see the README at https://github.com/openai/openai-python for the API.

You can run `openai migrate` to automatically upgrade your codebase to use the 1.0.0 interface.

Alternatively, you can pin your installation to the old version, e.g. `pip install openai==0.28`

A detailed migration guide is available here: https://github.com/openai/openai-python/discussions/742    


This happened because the OpenAI Python library recently updated (v1.0+).  

### How I Fixed It
- Option A: Downgrade to `openai==0.28` → works but not future-proof.  
- ✅ Option B (chosen): Update the code to use the new SDK interface (`client.chat.completions.create`).  
This fixed the error, and my bot now runs successfully.

## Step 2: Fixing ImportError

When I tried running the code with `from openai import OpenAI`,  
I got this error:

ImportError: cannot import name 'OpenAI' from 'openai'


This happened because my `openai` library was still on an older version.  

### Solution
- I had **two options**:  
  1. Upgrade `openai` → use new SDK (`client = OpenAI()`).  
  2. Downgrade `openai` → use old SDK (`openai.ChatCompletion.create`).  

I chose [whichever path you pick]. After this, my bot finally ran successfully without errors.

## Step 3: OpenAI v2.0.1 Import Fix

After upgrading, I was on OpenAI `v2.0.1`.  
Initially, I got an import error with `from openai import OpenAI`.

### Debugging
- I checked my version using `pip show openai`.
- Saw it was `2.0.1`, which supports the new `OpenAI` client.
- Solution: ensure the correct import (`from openai import OpenAI`) and reinstall package if needed.

After this fix, my bot worked properly and I could ask it questions from the terminal.

## Step 5: Switching to Hugging Face (Local Model)

Because my OpenAI free credits expired, I needed a free alternative.  
Instead of depending on an external API, I decided to run a **Hugging Face model locally**.

### Choice of Model
- I picked `google/flan-t5-small` because:
  - It’s lightweight (~80MB).
  - Runs well on CPU (no GPU needed).
  - Can handle Q&A, summarization, and general instructions.

### How to Run
- Install dependencies:
  ```bash
  pip install transformers torch

## Step 6: Transformer Pipeline Import Error

When I tried using Hugging Face `pipeline`, I got this error:

ModuleNotFoundError: Could not import module 'pipeline'...
RuntimeError: operator torchvision::nms does not exist


### Debugging
- This happened because `torchvision` was installed, but I didn’t need it for text-only models.
- `transformers` tried to import vision modules even though my project was text-only.

### Solution
- I uninstalled `torchvision` (`pip uninstall -y torchvision`).
- Installed CPU-only PyTorch.
- Loaded the model directly with `AutoTokenizer` and `AutoModelForSeq2SeqLM` instead of `pipeline`.

Now my bot works locally with `flan-t5-small` (fast, lightweight, no GPU needed).

## Step 7: Minimum Working Bot

After fixing all the errors (OpenAI quota, import issues, and transformers pipeline bug),  
I finally got my **Local AI Q&A Bot** running with `flan-t5-small`.

### Example Run

🤖 Welcome to the Local AI Q&A Bot (Flan-T5 Small)!
Type 'exit' to quit.

You: tell me about yourself
Bot: if you are a sexy person, you may want to know about your sexy personality.


### Reflection
- The bot **works**, but small local models sometimes give funny or off-topic answers.
- For this assignment, the goal was to show **effort, resourcefulness, and creativity**, not to build a perfect product.
- I now have a working command-line app that answers questions using AI.


note: my computer is not powerful, so i am just using a smaller model, but it can easily be change to a powerful model for better answer!

## Step 8: Adding a Streamlit UI

To go beyond the minimum, I built a simple **web UI** using Streamlit.  
Now my bot is not only command-line based, but also has a user-friendly interface.

### How to Run
1. Install Streamlit:
   ```bash
   pip install streamlit
2. Run the app:
   streamlit run app_streamlit.py

### Screenshot
![alt text](image.png)
![alt text](image-1.png)

### Reflection

Adding Streamlit made the bot look much more polished.
Even though the model is small, the UI makes it easier to interact with.

⚡ Extra polish idea:  
- Add a **conversation history** in the UI.  
- Or add a **dropdown for different models** (`flan-t5-small`, `distilbert`, etc.).  
- connect it to the internet, for web search.
- train the ai model to pull the correct information faster, using RL.# ai-qa-bot
