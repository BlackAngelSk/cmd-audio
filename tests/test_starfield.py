"""Tests for the spatial theme, its preset/scene pack and the starfield module."""

from __future__ import annotations

import sys

import pytest

import cmd_audio.config as cfg
import cmd_audio.main as main
from cmd_audio.utils import visible_len
from cmd_audio.visual import (
    ALL_VISUAL_MODULES,
    VisualState,
    compose_center_panel,
    render_starfield,
    render_visual_module,
)


@pytest.fixture(autouse=True)
def _restore_theme():
    """apply_theme mutates module globals, so put the default back."""
    yield
    cfg.apply_theme("matrix")


def _state() -> VisualState:
    return VisualState(
        node_rows=[], file_rows=[], firewall_state="OFFLINE",
        crypto_algo="RSA-2048", port_rows=[], admin_rows=[], last_refresh=0.0,
    )


class TestSpatialTheme:
    def test_registered(self) -> None:
        assert "spatial" in cfg.THEMES
        assert "spatial" in cfg.THEME_STYLES
        assert len(cfg.THEMES["spatial"]) == 3

    def test_apply_theme_sets_palette(self) -> None:
        assert cfg.apply_theme("spatial") == "spatial"
        style = cfg.THEME_STYLES["spatial"]
        assert cfg.GREEN_BRIGHT == style["bright"]
        assert cfg.GREEN_DIM == style["dim"]
        assert cfg.GREEN_DARK == style["dark"]
        assert cfg.CURRENT_STYLE["bar_on"] == "▮"

    def test_preset_targets_the_theme(self) -> None:
        preset = cfg.PRESETS["spatial"]
        assert preset["theme"] == "spatial"
        assert preset["scene_sync"] in ("adaptive", "bpm", "hybrid")
        # A brickwalled master already sits near the top of the level range,
        # so the preset has to leave headroom instead of adding gain.
        assert preset["sensitivity"] < 1.0
        assert "starfield" in preset["modules"].split(",")

    def test_scene_pack_weights_starfield(self) -> None:
        pack = cfg.SCENE_PACKS["spatial"]
        assert pack["module_weights"]["starfield"] > 1.0


class TestStarfieldModule:
    def test_registered(self) -> None:
        assert "starfield" in ALL_VISUAL_MODULES

    @pytest.mark.parametrize("width,height", [(20, 2), (44, 5), (68, 7), (120, 12)])
    def test_shape(self, width: int, height: int) -> None:
        lines = render_starfield(0.6, False, width, height, state=_state(), module_level=0.6)
        assert len(lines) == height
        for line in lines:
            assert visible_len(line) == width

    def test_hud_on_tall_panels(self) -> None:
        lines = render_starfield(0.6, False, 68, 7, state=_state(), module_level=0.6)
        assert "ALT" in lines[0]
        assert "VEL" in lines[0]

    def test_no_hud_on_short_panels(self) -> None:
        lines = render_starfield(0.6, False, 68, 4, state=_state(), module_level=0.6)
        assert "ALT" not in lines[0]

    def test_planet_limb_is_drawn(self) -> None:
        lines = render_starfield(0.6, False, 68, 7, state=_state(), module_level=0.6)
        limb = "".join(lines[-2:])
        assert any(glyph in limb for glyph in "▁▂▃▄▅▆▇█")

    def test_beat_draws_warp_streaks(self) -> None:
        calm = render_starfield(0.9, False, 80, 9, state=_state(), module_level=0.9)
        warp = render_starfield(0.9, True, 80, 9, state=_state(), module_level=0.9)
        assert "WARP" in warp[0]
        assert "WARP" not in calm[0]
        trails = lambda lines: sum(line.count("─") + line.count("═") for line in lines)
        assert trails(warp) > trails(calm)

    def test_state_keeps_the_star_field(self) -> None:
        state = _state()
        render_starfield(0.5, False, 60, 8, state=state, module_level=0.5)
        assert len(state.starfield_stars) > 0
        seeded = len(state.starfield_stars)
        render_starfield(0.5, False, 60, 8, state=state, module_level=0.5)
        assert len(state.starfield_stars) == seeded

    def test_stateless_call_still_renders(self) -> None:
        lines = render_starfield(0.5, False, 60, 8, state=None)
        assert len(lines) == 8

    def test_dispatch_by_name(self) -> None:
        lines = render_visual_module("starfield", 0.5, False, 60, 8, _state(), {"starfield": 0.5})
        assert len(lines) == 8


class TestCenterPanelLayout:
    def test_sections_fill_the_panel(self) -> None:
        body = ["row"] * 40
        for center_h in (26, 39):
            out = compose_center_panel(40, center_h, body, body, body, body,
                                       module_names=["a", "b", "c", "d"])
            assert len(out) == center_h

    def test_module_body_matches_what_is_kept(self) -> None:
        # The renderer must be told the same body height compose keeps, or the
        # module's last rows get clipped.
        center_h = 39
        section_h = max(2, center_h // 4)
        body_h = max(1, section_h - 1)
        body = [f"line{i}" for i in range(body_h)]
        out = compose_center_panel(40, center_h, body, body, body, body,
                                   module_names=["a", "b", "c", "d"])
        assert any(line.strip() == body[-1] for line in out)


class TestModulesFlag:
    def test_keeps_known_modules(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(sys, "argv", ["cmd-audio", "--modules", "starfield,nodes,bogus"])
        args = main.parse_args()
        assert args.modules == "starfield,nodes"

    def test_unknown_list_falls_back_to_cycle(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(sys, "argv", ["cmd-audio", "--modules", "bogus,alsonope"])
        args = main.parse_args()
        assert args.modules == ""

    def test_preset_pins_modules(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(sys, "argv", ["cmd-audio", "--preset", "spatial"])
        args = main.parse_args()
        assert args.theme == "spatial"
        assert args.modules.split(",")[0] == "starfield"
