# Contributing

Contributions are welcome, and they are greatly appreciated!
Every little bit helps, and credit will always be given.

You can contribute in many ways:

## Types of Contributions

### Report Bugs

Report bugs at [https://github.com/yukihiko-shinoda/cookiecutter-pypackage/issues](https://github.com/yukihiko-shinoda/cookiecutter-pypackage/issues)

If you are reporting a bug, please include:

- Your operating system name and version.
- Any details about your local setup that might be helpful in troubleshooting.
- Detailed steps to reproduce the bug.

### Fix Bugs

Look through the GitHub issues for bugs. Anything tagged with "bug"
and "help wanted" is open to whoever wants to implement a fix for it.

### Implement Features

Look through the GitHub issues for features.
Anything tagged with "enhancement" and "help wanted" is open
to whoever wants to implement it.

### Write Documentation

Cookiecutter PyPackage could always use more documentation,
whether as part of the official docs, in docstrings,
or even on the web in blog posts, articles, and such.

### Submit Feedback

The best way to send feedback is to file an issue at
[https://github.com/yukihiko-shinoda/cookiecutter-pypackage/issues](https://github.com/yukihiko-shinoda/cookiecutter-pypackage/issues).

If you are proposing a new feature:

- Explain in detail how it would work.
- Keep the scope as narrow as possible, to make it easier to implement.
- Remember that this is a volunteer-driven project,
  and that contributions are welcome :)

<!-- markdownlint-disable no-trailing-punctuation -->
## Get Started!
<!-- markdownlint-enable no-trailing-punctuation -->

Ready to contribute?
Here's how to set up `cookiecutter-pypackage` for local development.
Please note this documentation assumes you already have [uv] and [Git] installed and ready to go.

1\. Fork the `cookiecutter-pypackage` repo on GitHub.

2\. Clone your fork locally:

```console
cd path_for_the_repo
git clone git@github.com:YOUR_NAME/cookiecutter-pypackage.git
```

3\. Set up your development environment.

   The recommended way is to use [docker-compose-python-development](https://github.com/yukihiko-shinoda/docker-compose-python-development),
   which provides a pre-configured Docker-based environment for Python projects.
   Follow the setup instructions in that repository, then clone this repo into its workspace.

   Alternatively, install dependencies directly with `uv`:

```console
uv sync
```

4\. Create a branch for local development:

```console
git checkout -b name-of-your-bugfix-or-feature
```

Now you can make your changes locally.

5\. When you're done making changes, check that your changes pass flake8.
Since, this package contains mostly templates
the flake should be run for tests directory:

```console
flake8 ./tests
```

6\. The next step would be to run the test cases.
`cookiecutter-pypackage` uses pytest, you can run PyTest.
Before you run pytest you should ensure all dependancies are installed:

```console
pip install -rrequirements_dev.txt
pytest ./tests
```

If you get any errors while installing cryptography package
(something like `#include <openssl/aes.h>`).
Please update your pip version and try again:

```console
pip install -U pip
```

7\. Before raising a pull request you should also run tox.
   This will run the tests across different versions of Python:

```console
tox
```

If you are missing flake8, pytest and/or tox,
just `pip install` them into your virtualenv.

8\. If your contribution is a bug fix or new feature,
   you may want to add a test to the existing test suite.
   See section Add a New Test below for details.

9\. Commit your changes and push your branch to GitHub:

```console
git add .
git commit -m "Your detailed description of your changes."
git push origin name-of-your-bugfix-or-feature
```

10\. Submit a pull request through the GitHub website.

## Pull Request Guidelines

Before you submit a pull request, check that it meets these guidelines:

1. The pull request should include tests.

2. If the pull request adds functionality, the docs should be updated.
   Put your new functionality into a function with a docstring,
   and add the feature to the list in README.md.

3. The pull request should work for
   Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13, 3.14, and 3.15.
   Check [Actions · yukihiko-shinoda/cookiecutter-pypackage](https://github.com/yukihiko-shinoda/cookiecutter-pypackage/actions)
   and make sure that the tests pass for all supported Python versions.

## Add a New Test

When fixing a bug or adding features,
it's good practice to add a test to demonstrate your fix
or new feature behaves as expected. These tests should focus on
one tiny bit of functionality and prove changes are correct.

To write and run your new test, follow these steps:

1\. Add the new test to `tests/test_bake_project.py`.
Focus your test on the specific bug or a small part of the new feature.

2\. If you have already made changes to the code,
stash your changes and confirm all your changes were stashed:

```console
git stash
git stash list
```

3\. Run your test and confirm that your test fails.
If your test does not fail,
rewrite the test until it fails on the original code:

```console
pytest ./tests
```

4\. (Optional) Run the tests with tox to ensure that
the code changes work with different Python versions:

```console
tox
```

5\. Proceed work on your bug fix or new feature or restore your changes. To
restore your stashed changes and confirm their restoration:

```console
git stash pop
git stash list
```

6\. Rerun your test and confirm that your test passes. If it passes,
congratulations!

[cookiecutter]: https://github.com/yukihiko-shinoda/cookiecutter-pypackage
[uv]: https://docs.astral.sh/uv/getting-started/installation/
[Git]: https://git-scm.com/book/en/v2/Getting-Started-Installing-Git
