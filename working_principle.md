
# Working Principle

The PCB Design Rule Analyzer works by examining PCB layout
information and comparing it with predefined design rules.

1. Input Collection:
   The system reads PCB board dimensions, component positions,
   track coordinates, track widths, and clearance requirements
   from a sample input file.

2. Data Processing:
   The input data is converted into structured Python objects
   representing the PCB board, components, tracks, and rules.

3. Boundary Checking:
   The analyzer checks whether components and track endpoints
   remain within the specified PCB board dimensions.

4. Track Width Verification:
   Track widths are compared with the minimum permitted width
   to identify undersized PCB connections.

5. Component Overlap Detection:
   The system compares component positions and dimensions
   to identify overlapping components.

6. Clearance Checking:
   The distance between component boundaries is calculated
   and compared with the minimum clearance requirement.

7. Violation Reporting:
   All detected violations are collected and displayed
   in the terminal and saved in an output report.

The system helps identify basic PCB layout problems before
the manufacturing stage.
