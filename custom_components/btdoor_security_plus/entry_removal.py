"""Delete the files that a removed configuration entry leaves behind."""

from __future__ import annotations

import logging
import shutil
from contextlib import suppress
from pathlib import Path

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import issue_registry as ir
from homeassistant.helpers.storage import Store

from .const import DOMAIN, STORAGE_VERSION
from .sentence_manager import remove_sentences

_LOGGER = logging.getLogger(__name__)

STORE_SUFFIXES = ("", ".runtime_events", ".call_journal")
_ENTRY_FOLDERS = ("logs", "support")


def _remove_files(config_root: Path, entry_id: str, last_entry: bool) -> None:
    """Remove exports, logs and reports of one entry, then the folders left empty.

    Certificates and files that the integration did not create are never touched.
    """
    shared = config_root / DOMAIN
    component = config_root / "custom_components" / DOMAIN
    folders = [root / name / entry_id for root in (component, shared) for name in _ENTRY_FOLDERS]
    for path in (shared / "exports" / f"call-journal-{entry_id}.json", *folders):
        try:
            if path.is_dir() and not path.is_symlink():
                shutil.rmtree(path)
            else:
                path.unlink(missing_ok=True)
        except OSError as err:
            _LOGGER.warning("A BTDoor Security+ file could not be removed: %s", err)
    if last_entry:
        try:
            remove_sentences(config_root)
        except OSError as err:
            _LOGGER.warning("The BTDoor Security+ sentences could not be removed: %s", err)
    for folder in (*(path.parent for path in folders), shared / "exports", shared):
        with suppress(OSError):
            folder.rmdir()  # Succeeds only when the folder is empty.


async def async_remove_entry_files(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Remove saved state, history, private exports, logs and voice sentences."""
    for suffix in STORE_SUFFIXES:
        store: Store[dict[str, object]] = Store(
            hass, STORAGE_VERSION, f"{DOMAIN}.{entry.entry_id}{suffix}"
        )
        await store.async_remove()
    ir.async_delete_issue(hass, DOMAIN, f"missing_certificate_{entry.entry_id}")
    # Voice sentences are shared by every gateway.
    last_entry = all(
        other.entry_id == entry.entry_id for other in hass.config_entries.async_entries(DOMAIN)
    )
    if last_entry:
        ir.async_delete_issue(hass, DOMAIN, "assist_sentences_restart_required")
    await hass.async_add_executor_job(
        _remove_files, Path(hass.config.path()), entry.entry_id, last_entry
    )
