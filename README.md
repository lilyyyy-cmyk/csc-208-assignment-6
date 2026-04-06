# Measuring Registrar Performance

## Step 1 — Implement student_exists()

Add the following method to both versions of the Registrar class:

**Required behavior:**
- Takes a student ID (sid)
- Returns True if the student exists, False otherwise

## Step 2 — Write a Single Experiment

Write a function that runs one experiment for a given value of N. It should take as input the value of N.

The experiment must:
1. Create a new Registrar instance
(You will run your experiments separately for the list and dictionary versions)
2. Populate it with N students, using SIDs:    
`0, 1, 2, ..., N-1` - it's okay if they have the same name as long as they have different SID numbers.
3. Run 1000 trials of student_exists() for best case, average case (middle value), and worst case scenarios.

The experiment should average each of the trials to produce mean values for each case that will output to the CLI or a file.

### Output Format

For each value of N, output something like:

```csv
1000, 0.000001, 0.000010, 0.000020
```

Where the first value is the N, the second is the best, then average, then worst.

You may print to the terminal, OR write to a file (highly recommended for plotting).

## Step 3 — Run Experiments Across Increasing N

Write a main() function that runs experiments across a range of values of N from 1000 to 1,000,000 (inclusive) stepping up the number of values by 10,000 at each step. For each value of N, call your experiment function

Before starting the experiments, I recommend that you write a header for the output so that it can be more easily read:

```
N, best_case, average_case, worst_case
```

That will help keep the output nice and organized.

## Step 4 - Write up and Plot Results
After collecting data for both implementations of Registrar (List vs Dict) organize your results into three line charts:

- List: worst, average, best
- Dict: worst, average, best
- Worst case for List vs Worst case for Dict

Then, in 250-500 words (500 max), write up your results, answering the following questions:
1. Does this behave as predicted, based on what you know about O() classifications for these data structures?
2. What are the practical consequences for each implementation with respect to operational time and space? Do not just flatly say one is better - under what circumstances and/or uses of a registrar would it matter the most?

## Critical Notes
1. Do NOT include setup time in your measurements:
    ```python
    start = time()
    registrar = Registrar()
    # populate students
    # run trials
    end = time()
    ```
    In this example, the Registrar is created and the N students are created inside the timed interval, which will confuse the results. Instead, make sure to only time the interval in which the Registrar is searching for a student.
2. Keep the structure unchanged during trials. Do not add or remove students during timing or modify the registrar.
3. Use the SAME experiment code for both implementations. The only change should be which file you are importing the Registrar class from (Registrar.py contains the dict version, Registrar_List.py contains the list version).
4. Do not try to time 1000 individual experiments, sum the results, then divide by 1000. Instead, time the full 1000 experiments, then divide by 1000. It will give you much cleaner results.

## Extra Credit
Use `timeit` instead of `time`. 
