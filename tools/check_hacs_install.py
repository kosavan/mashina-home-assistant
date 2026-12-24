"""Install the public integration with HACS into a fresh HA config directory."""

import asyncio
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from aiogithubapi import GitHub, GitHubAPI
from aiogithubapi.const import ACCEPT_HEADERS
from aiohttp import ClientSession
from awesomeversion import AwesomeVersion
from homeassistant import loader
from homeassistant.const import __version__ as HA_VERSION
from homeassistant.core import HomeAssistant

from custom_components.hacs.base import HacsBase
from custom_components.hacs.enums import HacsCategory
from custom_components.hacs.utils.queue_manager import QueueManager

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = Path("custom_components/mashina")


async def check():
    source = ROOT / COMPONENT
    version = json.loads((source / "manifest.json").read_bytes())["version"]
    repository = os.environ["GITHUB_REPOSITORY"]
    with TemporaryDirectory() as config:
        # HACS was imported from a separate checkout before the HA loader ran.
        # Let both projects share the same custom_components namespace.
        (Path(config) / "custom_components").mkdir()
        sys.path.insert(0, config)
        hass = HomeAssistant(config)
        loader.async_setup(hass)
        assert "mashina" not in await loader.async_get_custom_components(hass)
        async with ClientSession() as session:
            hacs = HacsBase()
            hacs.hass = hass
            hacs.session = session
            hacs.queue = QueueManager(hass=hass)
            hacs.core.config_path = hass.config.path()
            hacs.core.ha_version = AwesomeVersion(HA_VERSION)
            hacs.version = AwesomeVersion("0.0.0")
            hacs.system.running = True
            hacs.enable_hacs_category(HacsCategory.INTEGRATION)
            token = os.environ["GH_TOKEN"]
            hacs.configuration.token = token
            hacs.github = GitHub(token, session, headers={"Accept": ACCEPT_HEADERS["preview"]})
            hacs.githubapi = GitHubAPI(token=token, session=session, client_name="HACS/integration-test")
            await hacs.async_register_repository(repository, HacsCategory.INTEGRATION)
            repo = hacs.repositories.get_by_full_name(repository)
            assert repo is not None and repo.data.domain == "mashina"
            assert not repo.data.installed
            ref = f"v{version}" if os.environ["GITHUB_REF_TYPE"] == "tag" else "main"
            await repo.async_download_repository(ref=ref)
            assert repo.data.installed
            installed = Path(config) / COMPONENT
            for path in source.rglob("*"):
                if path.is_file() and "__pycache__" not in path.parts:
                    relative = path.relative_to(source)
                    assert (installed / relative).read_bytes() == path.read_bytes(), relative
            loaded = await loader.async_get_custom_components(hass)
            assert str(loaded["mashina"].version) == version
            assert Path(loaded["mashina"].file_path).resolve() == installed.resolve()
            print(f"HACS installed {repository}@{ref}. Home Assistant {HA_VERSION} found MASHINA {version}.")
            print("All installed integration files match the checked-out source.")


if __name__ == "__main__":
    asyncio.run(check())
