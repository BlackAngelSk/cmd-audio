"""Tests for the reflux theme (Drunken Goddess Reflux) and the pandemonium module."""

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
    render_pandemonium,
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


class TestRefluxTheme:
    def test_registered(self) -> None:
        assert "reflux" in cfg.THEMES
        assert "reflux" in cfg.THEME_STYLES
        assert len(cfg.THEMES["reflux"]) == 3

    def test_apply_theme_sets_palette(self) -> None:
        assert cfg.apply_theme("reflux") == "reflux"
        style = cfg.THEME_STYLES["reflux"]
        assert cfg.GREEN_BRIGHT == style["bright"]
        assert cfg.GREEN_DIM == style["dim"]
        assert cfg.GREEN_DARK == style["dark"]
        assert cfg.CURRENT_STYLE["bar_on"] == "▮"

    def test_only_reflux_carries_the_puke_accent(self) -> None:
        assert "accent" in cfg.THEME_STYLES["reflux"]
        others = [n for n, s in cfg.THEME_STYLES.items() if n != "reflux" and "accent" in s]
        assert others == []

    def test_preset_targets_the_theme(self) -> None:
        preset = cfg.PRESETS["reflux"]
        assert preset["theme"] == "reflux"
        assert preset["scene_sync"] in ("adaptive", "bpm", "hybrid")
        # The game's theme song is brickwalled near the top of the level range,
        # so the preset has to leave headroom instead of adding gain.
        assert preset["sensitivity"] < 1.0
        assert preset["modules"].split(",")[0] == "pandemonium"

    def test_scene_pack_weights_pandemonium(self) -> None:
        pack = cfg.SCENE_PACKS["reflux"]
        assert pack["module_weights"]["pandemonium"] > 1.0


class TestPandemoniumModule:
    def test_registered(self) -> None:
        assert "pandemonium" in ALL_VISUAL_MODULES

    @pytest.mark.parametrize("width,height", [(20, 2), (44, 5), (58, 7), (120, 12)])
    def test_shape(self, width: int, height: int) -> None:
        lines = render_pandemonium(0.6, False, width, height, state=_state(), module_level=0.6)
        assert len(lines) == height
        for line in lines:
            assert visible_len(line) == width

    def test_shows_the_intoxication_meter(self) -> None:
        lines = render_pandemonium(0.6, False, 58, 7, state=_state(), module_level=0.6)
        assert "INTOX" in lines[0]
        assert "/14" in lines[0]

    def test_wide_panel_shows_both_meters(self) -> None:
        lines = render_pandemonium(0.6, False, 96, 9, state=_state(), module_level=0.6)
        assert "YOU" in lines[0]
        assert "FEMME" in lines[0]

    def test_glasses_are_drawn(self) -> None:
        lines = render_pandemonium(0.6, False, 58, 7, state=_state(), module_level=0.6)
        body = "\n".join(lines)
        # two rows of walls per glass, three glasses
        assert body.count("╲") == 6
        assert body.count("╱") == 6

    def test_glasses_share_one_fill(self) -> None:
        # Poured and shuffled: you cannot tell which glass holds what, so the
        # three glasses must carry identical liquid glyphs.
        from cmd_audio.utils import strip_ansi

        lines = render_pandemonium(0.75, False, 58, 7, state=_state(), module_level=0.75)
        row = next(line for line in lines if strip_ansi(line).count("╲") == 3)
        text = strip_ansi(row)
        interiors = [text[i + 1] for i, ch in enumerate(text) if ch == "╲"]
        assert len(interiors) == 3
        assert interiors[0] == interiors[1] == interiors[2]

    def test_beat_raises_reflux_vapour(self) -> None:
        cfg.apply_theme("reflux")
        accent = cfg.THEME_STYLES["reflux"]["accent"]
        calm = render_pandemonium(0.5, False, 80, 9, state=_state(), module_level=0.5)
        beat = render_pandemonium(0.9, True, 80, 9, state=_state(), module_level=0.9)
        assert accent not in "".join(calm)
        assert accent in "".join(beat)

    def test_mood_words_scale_with_level(self) -> None:
        def hud(level: float) -> str:
            return render_pandemonium(level, False, 58, 7, state=_state(), module_level=level)[0]

        assert "SOBER" in hud(0.1)
        assert "WRECKED" in hud(0.9)
        assert "PUKE!" in hud(1.0)

    def test_dispatch_by_name(self) -> None:
        lines = render_visual_module("pandemonium", 0.5, False, 58, 7, _state(), {})
        assert len(lines) == 7


class TestStarfieldModule:
    def test_registered(self) -> None:
        assert "starfield" in ALL_VISUAL_MODULES

    @pytest.mark.parametrize("width,height", [(20, 2), (44, 5), (68, 7), (120, 12)])
    def test_shape(self, width: int, height: int) -> None:
        lines = render_starfield(0.6, False, width, height, state=_state(), module_level=0.6)
        assert len(lines) == height
        for line in lines:
            assert visible_len(line) == width

    def test_planet_limb_is_drawn(self) -> None:
        lines = render_starfield(0.6, False, 68, 7, state=_state(), module_level=0.6)
        limb = "".join(lines[-2:])
        assert any(glyph in limb for glyph in "▁▂▃▄▅▆▇█")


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
        monkeypatch.setattr(sys, "argv", ["cmd-audio", "--modules", "pandemonium,nodes,bogus"])
        args = main.parse_args()
        assert args.modules == "pandemonium,nodes"

    def test_unknown_list_falls_back_to_cycle(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(sys, "argv", ["cmd-audio", "--modules", "bogus,alsonope"])
        args = main.parse_args()
        assert args.modules == ""

    def test_preset_pins_modules(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(sys, "argv", ["cmd-audio", "--preset", "reflux"])
        args = main.parse_args()
        assert args.theme == "reflux"
        assert args.modules.split(",")[0] == "pandemonium"
