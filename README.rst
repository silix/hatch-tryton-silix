==================
hatch-tryton-silix
==================

A ``hatchling`` plugin to manage Tryton's local dependencies.

Usage
=====

#. Include it as a plugin to your ``pyproject.toml``:

   .. code:: toml

      [build-system]
      requires = [
        "hatchling >= 1",
        "hatch-tryton-silix @ git+https://github.com/silix/hatch-tryton-silix.git",
        ]
      build-backend = 'hatchling.build'

#. And configure the plugin:

   .. code:: toml

      # List of custom local Tryton modules
      [tool.hatch.metadata.hooks.tryton-silix]
      custom_modules = ['trytonar_account_ar', 'trytonar_party_ar']
