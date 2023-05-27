# Running the Relay manually

I currently trigger Midnight Relay from the Python REPL or by running `python -m scripts.cli`. The CLI just reads the base schedule file and prints the reminder text for now.

As I keep building, I want a tiny `watch` loop that can ping each signal and log the time it fired.
