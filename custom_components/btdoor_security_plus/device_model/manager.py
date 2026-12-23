"""Device registry lifecycle for BTDoor Security+."""

from __future__ import annotations

from typing import Any

from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er

from ..visibility import visibility_for_entry
from .factory import ROOT_DEVICE_KINDS, DeviceKind, device_identifier, device_metadata
from .names import device_name, normalize_language


def find_device(registry: dr.DeviceRegistry, entry: Any, kind: DeviceKind) -> dr.DeviceEntry | None:
    """Return the logical device owned by this entry, if registered.

    Identifiers are unique only within one config entry in current Home Assistant
    releases. This lookup is available in every supported release.
    """
    identifier = device_identifier(entry, kind)
    for device in dr.async_entries_for_config_entry(registry, entry.entry_id):
        if identifier in device.identifiers:
            return device
    return None


async def async_register_devices(hass: Any, entry: Any) -> None:
    """Create visible devices, migrate managed names, and remove hidden modules."""
    registry = dr.async_get(hass)
    entity_registry = er.async_get(hass)
    visibility = visibility_for_entry(entry)

    for kind in DeviceKind:
        if visibility.is_visible(kind):
            continue
        device = find_device(registry, entry, kind)
        if device is None:
            continue
        for entity in list(
            er.async_entries_for_device(entity_registry, device.id, include_disabled_entities=True)
        ):
            if entity.config_entry_id == entry.entry_id:
                entity_registry.async_remove(entity.entity_id)
        registry.async_remove_device(device.id)

    # The gateway is always visible and is the first kind, so it exists before
    # the devices that link to it.
    gateway_device_id: str | None = None
    for kind in DeviceKind:
        if not visibility.is_visible(kind):
            continue
        metadata = device_metadata(entry, kind)
        device = registry.async_get_or_create(
            config_entry_id=entry.entry_id,
            identifiers=metadata["identifiers"],
            manufacturer=metadata["manufacturer"],
            model=metadata["model"],
            name=metadata["name"],
            sw_version=metadata["sw_version"],
            configuration_url=metadata["configuration_url"],
            serial_number=metadata.get("serial_number"),
        )
        if kind is DeviceKind.GATEWAY:
            gateway_device_id = device.id
        # Home Assistant preserves the original registry name after creation.
        # Explicitly migrate only integration-managed names. A user-assigned
        # name always wins and is never overwritten.
        expected_name = metadata["name"]
        updates: dict[str, Any] = {}
        if device.name_by_user is None and device.name != expected_name:
            updates["name"] = expected_name
        for field in ("manufacturer", "model", "sw_version"):
            if getattr(device, field) != metadata[field]:
                updates[field] = metadata[field]
        # Linking by device id works in every supported release; async_get_or_create
        # accepts it only in recent ones, which deprecate via_device.
        parent_id = None if kind in ROOT_DEVICE_KINDS else gateway_device_id
        if device.via_device_id != parent_id:
            updates["via_device_id"] = parent_id
        if updates:
            registry.async_update_device(device.id, **updates)


def device_registry_report(hass: Any, entry: Any) -> dict[str, Any]:
    """Return a sanitized-ready report for devices owned by this entry."""
    registry = dr.async_get(hass)
    language = normalize_language(getattr(entry.runtime_data, "language", "en"))
    devices: list[dict[str, Any]] = []

    for kind in DeviceKind:
        device = find_device(registry, entry, kind)
        if device is None:
            continue
        expected_name = device_metadata(entry, kind)["name"]
        devices.append(
            {
                "kind": kind.value,
                "device_id": device.id,
                "display_name": device.name_by_user or device.name,
                "integration_name": device.name,
                "name_by_user": device.name_by_user,
                "expected_name": expected_name,
                "name_matches_expected": device.name == expected_name,
                "manufacturer": device.manufacturer,
                "model": device.model,
                "sw_version": device.sw_version,
                "configuration_url": device.configuration_url,
                "via_device_id": device.via_device_id,
            }
        )

    return {
        "schema_version": 1,
        "entry_id": entry.entry_id,
        "resolved_language": language,
        "device_count": len(devices),
        "devices": devices,
    }


def device_translation_report(entry: Any) -> dict[str, Any]:
    """Return the resolved logical-device translation catalog."""
    raw_language = str(getattr(entry.runtime_data, "language", "en") or "en")
    resolved = normalize_language(raw_language)
    names = {
        kind.value: device_name(kind, resolved)
        for kind in DeviceKind
        if kind is not DeviceKind.GATEWAY
    }
    raw_base = raw_language.strip().lower().replace("_", "-").split("-", 1)[0]
    return {
        "schema_version": 1,
        "home_assistant_language": raw_language,
        "integration_language_mode": "home_assistant",
        "resolved_language": resolved,
        "fallback_to_english": raw_base not in {"en", "it", "fr", "de", "es", "nl"},
        "device_names": names,
    }
