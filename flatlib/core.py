"""Core computation that composes the arithmetic helpers.

Exercises an intra-package symbol edge (core.compute -> mathx.add / mathx.multiply)
so the Python symbol-graph extractor has something to bind inside a flat-layout
package discovered with no source_roots.
"""

from flatlib.mathx import add, multiply


def compute(a, b):
    """Combine add and multiply over two numbers."""
    return add(a, b) + multiply(a, b)
