"""
The glossary for every SRS of one product. Starter: copy this file to
products/<product>/srs/_glossary.py and replace the terms.

One list, shared by all the product's documents. When each generator kept
its own terms, a term in two documents was written twice and drifted.

A generator writes:

    from _glossary import glossary
    GLOSSARY = glossary()

and gets all of it. The glossary panel that shows the terms is part of the
shared page shell (toolkit/srs/srs_page.py).

Entries follow the glossary rule in .claude/skills/write-srs/references/writing-rules.md:
define a THING, in the shape 'A <category> that <what sets it apart>.', plus
at most one more sentence carrying the fact that stops a misreading. Not
behaviour (that is an FR), not a constraint (that is a business rule), and
never the values of an enum.
"""

TERMS = {
    '[ Term ]':
        '[ A <category> that <what sets it apart>. ]',
}


def glossary():
    """Every term, sorted for display. Shared by every SRS of the product."""
    return sorted(TERMS.items(), key=lambda e: e[0].lower())
