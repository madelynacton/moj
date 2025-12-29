# HW8 Linter Reflection: @jneblett

* **File(s) I cleaned:** test_models.py
* **What was the most common error `flake8` found in my file?** * **What is my opinion on this rule?** (e.g., "I agree, unused imports are messy," or "I disagree, I think 100-char lines are too short.")

The most common error is the F401 'pytest' imported not being used. It is the only error in this code. 

I agree that unused imports can clutter the code, making it harder to understand dependencies and can slow down module loading. If pytest isn't being used directly in the code, then it should be imported because it serves no purpose and should be removed.
