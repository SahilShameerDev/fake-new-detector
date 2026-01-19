import warnings
import re
import sys

# Filter warnings to error if any SyntaxWarning appears
warnings.simplefilter('error', SyntaxWarning)

try:
    print("Testing Regex Patterns...")
    # These matches what we wrote
    text = "Test [text] with special chars!"
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r"\W", " ", text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    print("Regex patterns compiled and executed without SyntaxWarning.")
except SyntaxWarning as e:
    print(f"FAILED: SyntaxWarning detected: {e}")
    sys.exit(1)
except Exception as e:
    print(f"FAILED: Regex execution error: {e}")
    sys.exit(1)

try:
    print("Testing Transformers Import...")
    from transformers import pipeline
    print("Transformers import successful.")
except ImportError as e:
    print(f"FAILED: Transformers import error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"FAILED: Transformers error: {e}")
    sys.exit(1)

print("VERIFICATION SUCCESSFUL")
