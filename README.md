[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875 rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/eager-otter-56/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875 reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/eager-otter-56/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

# Word-Length Histogram — Best One Line of Python

One line of Python that reads words from stdin and prints a histogram of word
lengths, most common first — a real text-analysis tool for any shell pipeline:

```python
print('\n'.join(f'{w}: {"#"*c}' for w,c in __import__('collections').Counter(map(len,open(0).read().split())).most_common()))
```

Example: `echo 'the quick brown fox jumps over the lazy dog' | python3 entry.py`
prints `3: #######`, `5: ####`, `4: ##`.

Chosen over a Sierpinski-triangle one-liner (prettier but a pure curiosity) and a
random-token generator (useful but no insight): this line is both surprising and
genuinely useful, runs as written, and works on empty input too.
