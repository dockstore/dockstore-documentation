Dockstore MCP Server
====================

The Dockstore MCP server lets AI assistants and agents search Dockstore and read
tools, workflows, and notebooks through the
`Model Context Protocol (MCP) <https://modelcontextprotocol.io/>`__. An assistant
connected to the server can do the same things you can do on the Dockstore
Search page and TRS API: find an entry, check its versions, and read its
descriptor and other files.

The server is read-only. It can only find published, non-hidden entries and
versions.

Connecting
----------

The server is hosted at ``https://dockstore.org/mcp``. No authentication is required.

Claude Code
~~~~~~~~~~~

.. code-block:: bash

    claude mcp add --transport http dockstore https://dockstore.org/mcp

Other MCP clients
~~~~~~~~~~~~~~~~~

Add ``https://dockstore.org/mcp`` as a streamable HTTP MCP server in your client's
settings.

Skills
------

The server provides agent skills, which are guidance files that teach an
assistant how to use Dockstore well. They are served as
``skill://<name>/SKILL.md`` resources and through the MCP skills extension
(``skills/list`` and ``skills/get``). The ``dockstore`` skill covers the tools,
the Dockstore instances, entry structure, registry discovery, and how to compare
entries across registries.

.. TODO: add the skill download or install steps and confirm the skill name.

Example tasks
-------------

* "Find published WDL workflows for variant calling, sorted by number of executions."
* "Show me the primary descriptor for the latest version of this workflow."
* "Does this tool exist in another TRS registry?"

Notes for agents
----------------

This section is written for AI agents that are using the server.

* If the ``dockstore`` skill is available, read ``skill://dockstore/SKILL.md`` before using any tool.
* Start with a search when you do not know an entry's identifier. Do not guess identifiers or file paths.
* Identifiers are the entry path behind a prefix: ``#workflow/github.com/org/repo/name``, ``#notebook/...``, or ``#service/...``. A tool is a bare path such as ``quay.io/org/repo``. A version identifier is the entry identifier, a colon, and the version name, for example ``#workflow/github.com/org/repo/name:v1.0``.
* Services are not indexed, so you cannot search for them.
* Unpublished and hidden entries cannot be found, so a missing entry does not prove that it does not exist.
* Link to entries with the website URL the server returns instead of building one yourself.

.. discourse::
    :topic_identifier: 12560
