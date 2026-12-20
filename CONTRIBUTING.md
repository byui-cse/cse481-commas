# Contributing to commas

Thank you for helping. These are the rules for a pull request. A maintainer will ask for anything that is missing, and it is quicker for everyone if nothing is.

## Before you start

- Build the project and run the tests (see the README). All of them should pass before you change anything.
- Look for an issue that describes what you want to change. If there is none, open one first.

## The change

- **One change in each pull request.** A fix and a tidy-up are two pull requests.
- **Tests.** A fix comes with a test that fails without it. A new feature comes with tests of what it does.
- **Style.** Write code that looks like the code around it. Lines are 88 characters at most. Every function has a docstring that says what it does in one line.
- **The changelog.** Add one line to `CHANGELOG.md`, under "Unreleased", for anything that a user of the library could notice.

## Commits

- **One commit in each pull request.** Squash before you ask for review.
- **The message** begins with the part of the library and a colon, in lower case, and then says what the commit does: `reader: keep quotes inside a quoted field`. The parts are `reader`, `table`, `writer`, `tests` and `docs`.
- Name the issue in the body of the message: `Fixes #12`.

## The pull request

Say what was wrong, what you changed, and how you know that it works. If your change makes commas give a different answer for input that it accepted before, say so plainly, under the heading "A change in behavior".

## AI assistance

You may use AI tools to write a contribution. If you do, say so in the pull request: which tool, and for what. You are responsible for every line, and a maintainer may ask you to explain any of them.

## Conduct

Be kind and be patient. The maintainers are volunteers.
