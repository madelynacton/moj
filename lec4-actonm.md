# HW8 Linter Reflection: @your-username

* **File(s) I cleaned:** [e.g., `moj/__init__.py`]

* **What was the most common error `flake8` found in my file?**
The main error found in my file was `E402: module level import not at top of file` which was also causing a circular import error. The error occured because 2 of the import statements weren't at the top of the file. To fix this I used the professor's recommendation which was telling flake8 to ignore the import statements using `# noqa: E402 `
 
* **What is my opinion on this rule?** (e.g., "I agree, unused imports are messy," or "I disagree, I think 100-char lines are too short.")
I disagree with this rule because while putting imports statements at the top of files to stay organized and keeps track of dependencies, as long as I'm not trying to use functionalities before they're declared I don't think it should matter where import statements go.
