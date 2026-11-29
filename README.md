
# PCB Design Rule Analyzer

## Description
PCB Design Rule Analyzer is a Python-based tool that checks
PCB layouts for common design violations. It analyzes track
width, component spacing, copper clearance, board boundaries,
and connectivity. The project helps identify potential layout
errors, improve design reliability, and support efficient PCB
verification before manufacturing.

## Features
- PCB board boundary checking
- Component overlap detection
- Minimum track width verification
- Component clearance checking
- Automatic violation detection
- Text-based analysis report generation

## Technologies Used
- Python 3
- Object-Oriented Programming
- File Handling
- Mathematical Calculations
- Unit Testing
- Git and GitHub

## Repository Structure
```text
PCB-Design-Rule-Analyzer/
├── src/
│   ├── main.py
│   ├── algorithm.py
│   ├── utilities.py
│   └── project.py
├── tests/
│   └── test_project.py
├── data/
│   ├── sample_input.txt
│   └── sample_output.txt
├── docs/
│   └── working_principle.md
├── README.md
└── LICENSE
```

## Installation
Make sure Python 3 is installed.

Clone the repository:

```bash
git clone https://github.com/your-username/PCB-Design-Rule-Analyzer.git
```

Navigate to the project directory:

```bash
cd PCB-Design-Rule-Analyzer
```

## Execution

Run the following command:

```bash
python src/main.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Sample Input
```text
BOARD 100 80
RULES 0.20 0.50
COMPONENT R1 10 10 5 5
COMPONENT C1 15.3 10 5 5
TRACK T1 10 20 40 20 0.30
TRACK T2 20 25 50 25 0.10
```

## Sample Output
```text
PCB DESIGN RULE ANALYSIS REPORT
========================================
1. Track T2: width 0.1 mm is below minimum 0.2 mm

Total violations: 1
```

## Scope 

1. To analyze PCB layouts and identify common design rule violations using Python.
2. To verify component placement, track width, clearance, and board boundary constraints.
3. To detect overlapping components and insufficient spacing between PCB components.
4. To generate automated reports highlighting design errors and rule violations.
5. To support basic PCB layout verification and improve design reliability before manufacturing.


## Working Principle

The PCB Design Rule Analyzer is a Python-based application that checks PCB layout information against predefined design rules to identify common design errors.
- Input Collection: The system accepts PCB board dimensions, component positions, track coordinates, track widths, and minimum clearance values through a text-based input file.
- Data Processing: The input information is read and converted into structured Python objects representing the PCB board, components, tracks, and design rules.
- Board Boundary Checking: The analyzer verifies whether all components and track endpoints are positioned within the specified PCB board dimensions.
- Track Width Verification: The system compares the width of each PCB track with the minimum permitted track width and identifies tracks that do not satisfy the requirement.
- Component Overlap Detection: The analyzer examines component positions and dimensions to detect overlapping components that may cause PCB layout problems.
- Clearance Checking: The distance between component boundaries is calculated and compared with the minimum clearance requirement to identify insufficient spacing.
- Violation Detection: All detected design rule violations are collected and classified according to their respective categories.
- Report Generation: Finally, the system displays the analysis results in the terminal and saves the detected violations in a sample output report.
Result: The analyzer helps identify basic PCB layout errors, supports design verification, and improves PCB layout reliability before the manufacturing stage.

## Applications
1. PCB layout verification.
2. Electronics circuit design education.
3. Identification of component placement errors.
4. Basic PCB manufacturing preparation.
5. Learning automated design rule checking.

## Limitations
1. Supports a custom text-based PCB input format only.
2. Does not directly import Gerber or KiCad PCB files.
3. Does not perform complete electrical connectivity checks.
4. Does not simulate electrical or thermal performance.
5. Does not replace professional PCB design rule checking tools.

## Author
Sainath Reddy

## Language
Python Programming language

## Domain
Electronics and Communication Engineering(ECE)

## License
Released under the MIT License.see LICENSE
