# Cookiecutter PyPackage

[![Test](https://github.com/yukihiko-shinoda/cookiecutter-pypackage/workflows/Test/badge.svg)](https://github.com/yukihiko-shinoda/cookiecutter-pypackage/actions?query=workflow%3ATest)
[![Maintainability](https://qlty.sh/gh/yukihiko-shinoda/projects/cookiecutter-pypackage/maintainability.svg)](https://qlty.sh/gh/yukihiko-shinoda/projects/cookiecutter-pypackage)
[![Code Coverage](https://qlty.sh/gh/yukihiko-shinoda/projects/cookiecutter-pypackage/coverage.svg)](https://qlty.sh/gh/yukihiko-shinoda/projects/cookiecutter-pypackage)

[Cookiecutter] template for a Python package, forked from [briggySmalls/cookiecutter-pypackage].

- Documentation: [https://yukihiko-shinoda.github.io/docs-cookiecutter-pypackage/](https://yukihiko-shinoda.github.io/docs-cookiecutter-pypackage/)

## Features

This template focus following:

- Target Python version: 3.7 - 3.15
- Dependency tracking using [uv]
- Linting provided by both [pylint], [flake8], [mypy] [executed by GitHub Actions]
- Formatting provided by [Ruff] [docformetter] [checked by GitHub Actions]
- Analyzing complexity provided by [mccabe] rule of [Ruff] (max complexity: 5) [checked by GitHub Actions]
- All development tasks (lint, format, analyze, test, etc) excluding deployment wrapped up in a python CLI by [invoke]
- Omit documentation workflows
  since this project targets early stages of development.
  In the early stages of development it is better to focus on providing
  working software and writing README.md than providing comprehensive
  documentation.

  @see [Manifesto for Agile Software Development](https://agilemanifesto.org/iso/en/manifesto.html)

## Quickstart

1\.

Install the latest Cookiecutter if you haven't installed it yet (this requires
Cookiecutter 1.4.0 or higher):

```console
pip install -U cookiecutter
```

2\.

Generate a Python package project:

```console
cookiecutter https://github.com/yukihiko-shinoda/cookiecutter-pypackage.git --checkout master-yukihiko-shinoda
```

Then, you will interactively prompt some choices of templated values,
for detail of templated values, see the [Prompts].

Then initialized project direcotry is created in current directory.

## Points to review after creating initialized project directory

1\.
Review support range if the one of your package is not Python 3.7 - 3.15

- .github/workflows/test.yml
- pyproject.toml
  - python_requires
  - classifiers
- docs/CONTRIBUTING.md -> Get Started! -> 5. oldest Python version

2\.

Pin wheel version in `pyproject.toml` and execute `uv lock`
if you prefer stability of deployment task.

## Remaining task after creating initialized project directory

1\.

Commit and push to GitHub repository.

2\.

Activate your created repository on [Qlty].

2-1\.

Login to [Qlty] and click \[Projects\] tab -> \[Add Project\] -> \[Select more repositories\].

2-2\.

Click \[Select repositories\] then search your created repository and click it, and lick \[Save\] button.

2-3\.

Open Qlty again and click \[Projects\] tab -> Click \[Add project\] -> Click \[Add\] button on the right of your created repository.

3\.

Enable [CodeQL default setup] on your created repository
(requires a public repository, or GitHub Code Security for a private one).

3-1\.

Open your created repository on GitHub and click \[Settings\] tab -> \[Advanced Security\] in the sidebar.

3-2\.

Click \[Set up\] on the right of \[CodeQL analysis\] -> \[Default\] -> \[Enable CodeQL\].

4\.

Set up [Dependabot auto-merge] on your created repository.

4-1\.

Click \[Settings\] tab -> \[General\],
then check \[Allow merge commits\] and \[Allow auto-merge\].

4-2\.

Click \[Settings\] tab -> \[Rules\] -> \[Rulesets\], then create an active branch ruleset for the default branch
which requires the status check `all-green` and requires branches to be up to date before merging.

Complete this step before the following steps.
Without required status checks, pull requests are merged immediately without waiting for CI.

4-3\.

Install the GitHub App for auto-merge on your created repository.
If you don't have it yet, see [Dependabot auto-merge] to create one.

4-4\.

Click \[Settings\] tab -> \[Secrets and variables\] -> \[Dependabot\],
then register `AUTO_MERGE_APP_CLIENT_ID` and `AUTO_MERGE_APP_PRIVATE_KEY`
(Dependabot can't read the secrets for Actions).

5\.

Issue API token at [PyPI] and register into secret of your GitHub repository
as name `pypi_password`

6\.

Create tag `v[0-9]+.[0-9]+.[0-9]+` and push to GitHub repository
to deploy into [PyPI].

Then, get your code on! 😎
Add your package dependencies to your `pyproject.toml` with `uv install`.

[briggySmalls/cookiecutter-pypackage]: https://github.com/briggySmalls/cookiecutter-pypackage
[Cookiecutter]: https://github.com/audreyr/cookiecutter
[uv]: https://pypi.org/project/uv/
[Ruff]: https://pypi.org/project/ruff/
[docformetter]: https://pypi.org/project/docformatter/
[pylint]: https://www.pylint.org/
[flake8]: https://pypi.org/project/flake8/
[mypy]: http://mypy-lang.org/
[mccabe]: https://docs.astral.sh/ruff/rules/complex-structure/
[invoke]: http://www.pyinvoke.org/
[Qlty]: https://qlty.sh/
[CodeQL default setup]: https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning
[Dependabot auto-merge]: https://github.com/yukihiko-shinoda/reusable-workflow-dependabot-auto-merge#quickstart
[PyPi]: https://pypi.python.org/pypi
[Prompts]: docs/prompts.md
