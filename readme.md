# LL(1) and SLR(1) Parser Generator  
## Project – Formal Languages and Compilers

### **Group Members**
- Erick Santiago Ochoa Barrueto

---

## **Environment and Tools Used**

### **Operating System**
- Ubuntu 22.04 LTS (recommended)  
- Also tested on Windows 10/11 using Python for Windows

### **Programming Language**
- Python 3.10.12  

### **Tools / Libraries**
- No external libraries are required  
- All modules use only the Python Standard Library  
- Editor used: Visual Studio Code (optional)

---

## **How to Run the Implementation**

### **1. Project Structure**

Place the following files in the same directory (or clone the github project):

grammar_parser.py
first_follow.py
ll1_table.py
ll1_parser.py
lr0_items.py
slr_table.py
slr_parser.py
compiler_driver.py <-- main executable
example_grammar.txt
README.md


The main program is **`compiler_driver.py`**.  
All other modules are imported automatically.

---

## **2. Grammar File Format**

The input grammar must follow these rules:

- One production per line  
- Format: `A -> symbols`  
- All symbols must be **space-separated**
- When a Non-terminal and terminal string production is present, must be write with no spaces  
- `e` is used to represent **epsilon**  
- The first nonterminal in the file is considered the **start symbol**  
- Alternatives must be written on separate lines (no `|`)

**Example #1:**

E -> E + T
E -> T
T -> T * F
T -> F
F -> ( E )
F -> id

**Example #2:**

S -> AB
A -> aA d
B -> bBc e


---

## **3. Running the Compiler Driver**

Run the program with:

- python3 compiler_driver.py

You will be prompted to enter the grammar file path, use the path of the txt file that comes with this project (grammar.txt)

---

## **4. Program Output Behavior**

After reading the grammar, the program automatically prints:

- FIRST sets  
- FOLLOW sets  
- LL(1) analysis (table or conflicts)  
- SLR(1) analysis (tables or conflicts)  
- LR(0) automaton states  

Based on the grammar classification, the program behaves as follows:

---

### **Case 1 – Grammar is BOTH LL(1) and SLR(1)**

You will see:

"Select a parser (T: for LL(1), B: for SLR(1), Q: quit):"

- Press **T** → Use LL(1) parser  
- Press **B** → Use SLR(1) parser  
- Press **Q** → Quit program  

After choosing a parser:

- Enter one input string per line  
- A full **parsing trace table** will be printed for each string  
- Then the program prints `yes` or `no`  
- An empty line returns to the selection menu

---

### **Case 2 – Grammar is only LL(1)**

The program prints:

"Grammar is LL(1)."

Then:

- Enter input strings one per line  
- For each string:  
  - The LL(1) **parsing trace** is printed  
  - Then the program prints `yes` or `no`  
- An empty line ends execution

---

### **Case 3 – Grammar is only SLR(1)**

The program prints:

"Grammar is SLR(1)."

Then:

- Enter input strings  
- For each string:  
  - The SLR(1) **parsing trace** is printed  
  - Then `yes` or `no` is shown  
- An empty line ends execution

---

### **Case 4 – Grammar is neither LL(1) nor SLR(1)**

The program prints:

Grammar is neither LL(1) nor SLR(1).

And execution terminates.

---

## **5. Example Input and Output**

There is some denominated "test" files, that you can run to test every single function, that also show how should inputs and outputs working, inside every test file, you can see a "lines" tuple that holds the grammar, change the grammar inside and you can change the test file output, also in the LL(1) and slr parser test file you can see a line that uses a string, thats the evaluable string for the proponed grammar, you can cange it to evaluate diferent parser answers to diferent strings in the grammar context

## **6. Known Limitations**

- Input strings must contain symbols separated by spaces unless they are single-character terminals.
- No lexical analysis stage (tokens are processed exactly as written).
- Error recovery is not implemented (rejects immediately when parsing fails).