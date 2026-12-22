# Greetings

A few small Python scripts that print greetings.

## Setup

The scripts use only the Python standard library, so there is nothing to install besides Python.

1. Install Python 3.6 or newer (the scripts use f-strings and type hints).
2. Clone the repository and move into it:

   ```sh
   git clone <repository-url>
   cd <repository-directory>
   ```

3. Run a script:

   ```sh
   python hello.py              # Hello, World!
   python greet.py Alice        # Hello, Alice!
   python thanks.py Alice       # Thank you, Alice!
   ```

`greet.py` and `thanks.py` take an optional name argument and default to `World`.
