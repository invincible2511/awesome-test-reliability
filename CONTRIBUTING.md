# Contributing

Thank you for helping. You can open an issue or a pull request. If you are unsure, [suggest the link in an issue](https://github.com/invincible2511/awesome-test-reliability/issues/new/choose) with one sentence on how it helps. You do not need to know Git for that.

## What fits

Anything that helps people to have tests they can trust in CI: explanations, research, experience reports and tools.

- It is useful as it is now. A tool works, has documentation and somebody looks after it.
- You have read it or tried it.
- It is about reliable or faster tests. General testing tools belong in general lists.
- Similar tools are welcome next to each other, so that people can choose. Say in the description what is different.

Small and new projects are welcome too. The number of stars does not matter.

## What does not fit

- Advertising pages and articles that mainly sell something.
- Archived tools, or tools without any change for two years. Exceptions are fine when nothing better exists.
- Commercial services outside their own section.

## Your own project

You may suggest your own project. Please say that it is yours. The same rules hold for the maintainer: flaketrap, made by the maintainer of this list, is marked and gets no better place than others.

Nobody can pay for a place here, and there are no sponsored entries.

If your project is already here and its description is wrong or out of date, tell us and we fix it. You know it best.

## How to write an entry

```md
- [Name](https://example.com) - What it does, in one plain sentence. `MIT`.
```

- Say what it does, not how good it is. The line ends with a period.
- Add the license for open source tools and the year for articles and papers.
- Keep tools in alphabetical order, and articles and papers in order of the year.
- Use one pull request for each entry, so that each can be discussed on its own.

A new section needs at least three entries.

## What happens with a pull request

1. Three checks run: the form and order of the entries, the usual rules for awesome lists, and all links. You can run the first one yourself with `python scripts/check.py format`. It needs only Python.
2. The maintainer opens the link and reads it. You get an answer either way, with the reason if it does not fit.
3. It is merged as one commit in your name.

## How the list stays correct

Every Monday a program opens every link and asks GitHub which projects were archived, moved or left alone for two years. What it finds goes into one issue. A project that is gone leaves the list. One that is only quiet stays if nothing better exists.

## Something is wrong or out of date

Please open an issue. That is as valuable as a new entry.

By taking part you agree to the [code of conduct](CODE_OF_CONDUCT.md).
