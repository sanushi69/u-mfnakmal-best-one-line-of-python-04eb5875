# Best One Line of Python — Entry 2: "A regex engine in one expression"

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/sanushi69/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/sanushi69/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

A complete backtracking regular-expression engine in a single Python
expression, built for the [make.fun Best One Line of Python bounty](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875).

## The line

```python
print((lambda f:[f(f,'a*b','aaab'),f(f,'a.c','abc'),f(f,'a*b','ba'),f(f,'colou*r','colour')])(lambda s,p,t:bool((not p and not t)or(len(p)>1 and p[1]=='*'and(s(s,p[2:],t)or(t and(p[0]=='.'or p[0]==t[0])and s(s,p,t[1:]))))or(t and p and(p[0]=='.'or p[0]==t[0])and s(s,p[1:],t[1:])))))
```

It matches patterns with `.` (any character) and `*` (zero or more of the
previous character) — the same core algorithm as a textbook regex matcher —
and proves itself on four cases, printing:

```
[True, True, False, True]
```

- `'a*b'` matches `'aaab'` (the star eats the a's, then `b`)
- `'a.c'` matches `'abc'` (`.` stands in for `b`)
- `'a*b'` does **not** match `'ba'` (wrong first letter)
- `'colou*r'` matches `'colour'` (the star stretches the `u`)

## How it works

`main.py` writes that line to `/output/entry.txt`, then runs it and asserts
the output is `[True, True, False, True]`. Pure standard library, no
network, no files read. Fully deterministic: reruns are byte-identical.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
