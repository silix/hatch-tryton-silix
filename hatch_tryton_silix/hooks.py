# This file is part of hatch-tryton-silix. The COPYRIGHT file at the top level
# of this repository contains the full copyright notices and license terms.

from hatchling.metadata.plugin.interface import MetadataHookInterface
from hatchling.plugin import hookimpl
from packaging.requirements import InvalidRequirement, Requirement
from packaging.utils import canonicalize_name


def _requirement_name(dep: str) -> str:
    try:
        name = Requirement(dep).name
    except InvalidRequirement:
        name = dep.split(';', 1)[0].strip()
    return canonicalize_name(name)


def _blocked_package_names(custom_modules: list[str]) -> set[str]:
    blocked = set()
    for module in custom_modules:
        module = module.strip()
        if not module:
            continue
        blocked.add(canonicalize_name(module))
    return blocked


class SilixMetadataHook(MetadataHookInterface):
    PLUGIN_NAME = 'tryton-silix'

    def _clean(self, dependencies, blocked):
        return [d for d in dependencies if _requirement_name(d) not in blocked]

    def update(self, metadata: dict) -> None:
        custom_modules = self.config.get('custom_modules', [])
        if not custom_modules:
            return
        blocked = _blocked_package_names(custom_modules)

        if isinstance(metadata.get('dependencies'), list):
            metadata['dependencies'] = self._clean(
                metadata['dependencies'], blocked)
        optional = metadata.get('optional-dependencies')
        if isinstance(optional, dict):
            for option, packages in optional.items():
                optional[option] = self._clean(packages, blocked)


@hookimpl
def hatch_register_metadata_hook():
    return SilixMetadataHook
