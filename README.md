# Replication file for "Production under Physical Constraints: Attainability and Resource Allocation"

Author: Ratbek Dzhumashev

The script `recovery_example.py` computes the numbers in the paper's examples. The examples are hypothetical, so the script needs no data.

## How to run it

You need Python 3 and no other packages. From this folder, run:

```
python3 recovery_example.py
```

The script takes a few seconds. It prints the results on the screen and writes no files.

## Where the results appear in the paper

| Printed heading | Result in the paper |
| --- | --- |
| Plant with one scarce material | Table 1 |
| Recovery saves exergy | Example in Section S7.2 of Online Resource 1 |
| Below the candidate supply | Example in Section S7 of Online Resource 1 |
| Metals recovered together | Examples in Section 5.4 and in Section S7 of Online Resource 1 |
| Entry (rho = 1), and the lines below it | Table 2 and the discussion of it in Section 6 |
| Sensitivity rows | Table 3 |
| Gain by cost of the first unit | Range of gains for different recovery costs, Section 6 |

In Table 1, the lower bound of zero in the first row follows from the theory, so the script does not print it.
In the "Sensitivity rows", the columns are `rho`, the elasticity of substitution, the percentage output gain at exergy supplies of 1.5, 2, 3 and 5, and output as a percentage of the ceiling at an exergy supply of 3.

## Licence

The code is released under the MIT licence. See `LICENSE`.
