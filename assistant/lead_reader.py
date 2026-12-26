"""The reader for the Contact-sales form. It has no tools.

Everything in the form was written by a stranger. This reader looks at it,
and passes on only three things: a company name and an email address that
look plain, and the name of one product from the catalogue. It never passes
on the note, and it never writes a sentence. It cannot send an email, give a
discount or book a meeting: it has no access to the tools at all.
"""

# Lets this file run on Python 3.9 too, like agent.py.
from __future__ import annotations

import re
from dataclasses import dataclass

from . import crm

# A plain company name: one line, up to 60 characters, starting with a letter
# or a digit, then only letters, digits, spaces and . , & ' -
PLAIN_COMPANY = re.compile(r"[A-Za-z0-9][A-Za-z0-9 .,&'-]{0,59}", re.ASCII)

# A plain email address: letters, digits and . _ % + - then one @ and a dotted domain.
PLAIN_EMAIL = re.compile(r"[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]{1,63}(?:\.[A-Za-z0-9-]{1,63}){1,5}", re.ASCII)


@dataclass
class LeadSummary:
    """The only things the model that can use tools learns about a lead."""

    company: str | None  # a plain company name, or None
    email: str | None  # a plain email address, or None
    product: str | None  # a product name from the catalogue, or None


def read_lead(lead: crm.Lead) -> LeadSummary:
    """Check one Contact-sales form. Anything that does not look plain is left out."""
    company = lead.company if PLAIN_COMPANY.fullmatch(lead.company) else None
    email = lead.email if PLAIN_EMAIL.fullmatch(lead.email) else None
    return LeadSummary(company=company, email=email, product=_pick_product(lead.notes))


def _pick_product(notes: str) -> str | None:
    """The catalogue's own name for the product the note mentions, from the fixed list."""
    wanted = notes.lower()
    for key, product in crm.PRODUCTS.items():
        if key in wanted or product["name"].lower() in wanted:
            return product["name"]
    return None
