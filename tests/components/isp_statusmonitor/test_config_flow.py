"""Testar config flow för ISP StatusMonitor Minimal."""

from custom_components.isp_statusmonitor import DOMAIN
import pytest

from homeassistant import config_entries
from homeassistant.core import HomeAssistant
from homeassistant.setup import async_setup_component


@pytest.mark.asyncio
async def test_user_flow_creates_entry(hass: HomeAssistant) -> None:
    """Testa att config flow kan skapa en entry."""
    await async_setup_component(hass, DOMAIN, {})

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] == "form"
    assert result["step_id"] == "user"

    result2 = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={}
    )
    assert result2["type"] == "create_entry"
    assert result2["title"] == "ISP StatusMonitor Minimal"
    assert result2["data"] == {}
