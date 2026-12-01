BankOCR Documentation
=====================

BankOCR is a Python application that parses OCR bank account numbers,
validates them using the modulo-11 checksum algorithm, and generates
annotated output files. The project is developed using an agentic SDLC
approach, TDD/BDD, Docker, and CI/CD.

.. toctree::
   :maxdepth: 2
   :caption: Overview:

   README
   opencode

.. toctree::
   :maxdepth: 2
   :caption: Architecture:

   architecture/01-introduction-and-goals
   architecture/02-constraints
   architecture/03-context-and-scope
   architecture/04-solution-strategy
   architecture/05-building-block-view
   architecture/06-runtime-view
   architecture/07-deployment-view
   architecture/08-crosscutting-concepts
   architecture/09-architecture-decisions
   architecture/10-quality-requirements
   architecture/11-risks-and-technical-debt
   architecture/12-glossary

.. toctree::
   :maxdepth: 2
   :caption: User Stories:

   user-stories/README
   user-stories/parsing
   user-stories/validation
   user-stories/processing

Indices and tables
==================

* :ref:`genindex`
* :ref:`search`
