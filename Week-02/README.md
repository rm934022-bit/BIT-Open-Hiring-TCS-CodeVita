# Week 2 • Arrays and strings in Python

Run the following commands from this folder. The functions are in `solutions.py` and use only Python 3.

```sh
python examples.py
python debug.py
python test_solutions.py
```

## Five solutions

1. **Second largest distinct number.** Remove duplicates with a set, sort it and take the second value from the end. If fewer than two different numbers remain, return `None`. For [8,4,8,6] the answer is 6.
2. **Move zeros to the end.** Copy nonzero values in their original order. Append enough zeros to restore the original length. [0,3,0,1,7] becomes [3,1,7,0,0].
3. **First unique character.** Count characters in a dictionary. A second pass in the original order finds the first count of one. In "swiss" that is "w". If every character repeats, return `None`. Case matters.
4. **Anagrams.** Lowercase both strings, remove whitespace and compare sorted letters. This preserves repeated letters. "Dormitory" matches "Dirty room".
5. **Missing number.** Assume the input has distinct integers from 1 to n with exactly one missing. Subtract the input sum from n(n+1)/2, where n is the input length plus one. For [1,2,5,4], 15 minus 12 gives 3.

## Debugging

Sorting [8,4,8,6] alone gives [4,6,8,8]. The second-last entry is still 8. The corrected function sorts distinct values first. Run the debug example to compare both answers. The test file checks four examples per function, including empty inputs.

AI-assisted practice problems for BIT Open Hiring Challenges.
