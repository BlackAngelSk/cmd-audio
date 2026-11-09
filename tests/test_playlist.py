"""Playing more than one track: several paths, a playlist file, repeat modes."""

from __future__ import annotations

import os

from cmd_audio import playlist


def _touch(path):
    with open(path, "wb") as fh:
        fh.write(b"\x00")


def test_resolve_tracks_joins_an_unquoted_path_with_spaces(tmp_path):
    track = tmp_path / "my song.mp3"
    _touch(track)
    assert playlist.resolve_tracks(["my", "song.mp3"]) == ["my song.mp3"]


def test_resolve_tracks_treats_several_existing_paths_as_a_playlist(tmp_path):
    a = tmp_path / "a.mp3"
    b = tmp_path / "b.mp3"
    _touch(a)
    _touch(b)
    assert playlist.resolve_tracks([str(a), str(b)]) == [str(a), str(b)]


def test_resolve_tracks_prefers_the_playlist_file(tmp_path):
    a = tmp_path / "a.mp3"
    _touch(a)
    pl = tmp_path / "list.txt"
    pl.write_text("a.mp3\n", encoding="utf-8")

    assert playlist.resolve_tracks([], str(pl)) == [str(a)]


def test_resolve_tracks_with_nothing_is_empty():
    assert playlist.resolve_tracks([]) == []
    assert playlist.resolve_tracks([""]) == []


def test_playlist_resolves_entries_next_to_the_file(tmp_path):
    """A playlist can sit next to the music it lists."""
    (tmp_path / "one.mp3").write_bytes(b"\x00")
    (tmp_path / "two.mp3").write_bytes(b"\x00")
    pl = tmp_path / "list.txt"
    pl.write_text("# comment\n\none.mp3\ntwo.mp3\n", encoding="utf-8")

    loaded = playlist.load_playlist_file(str(pl))
    assert loaded.tracks == [str(tmp_path / "one.mp3"), str(tmp_path / "two.mp3")]


def test_playlist_skips_missing_files_but_keeps_the_rest(tmp_path):
    (tmp_path / "one.mp3").write_bytes(b"\x00")
    pl = tmp_path / "list.txt"
    pl.write_text("one.mp3\nmissing.mp3\n", encoding="utf-8")

    assert playlist.load_playlist_file(str(pl)).tracks == [str(tmp_path / "one.mp3")]


def test_playlist_expands_the_home_directory(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    (tmp_path / "song.mp3").write_bytes(b"\x00")
    pl = tmp_path / "list.txt"
    pl.write_text("~/song.mp3\n", encoding="utf-8")

    assert playlist.load_playlist_file(str(pl)).tracks == [str(tmp_path / "song.mp3")]


def test_next_track_stops_at_the_end_by_default(tmp_path):
    pl = playlist.Playlist(tracks=["a", "b"], index=0)
    assert pl.next_track() == "b"
    assert pl.next_track() is None


def test_next_track_wraps_with_repeat_all():
    pl = playlist.Playlist(tracks=["a", "b"], index=1, repeat_mode="all")
    assert pl.next_track() == "a"


def test_prev_track_wraps_with_repeat_all():
    pl = playlist.Playlist(tracks=["a", "b"], index=0, repeat_mode="all")
    assert pl.prev_track() == "b"


def test_prev_track_clamps_at_the_start_without_repeat():
    pl = playlist.Playlist(tracks=["a", "b"], index=0)
    assert pl.prev_track() == "a"


def test_shuffle_still_visits_every_track_once():
    pl = playlist.Playlist(tracks=list("abcdef"))
    pl.shuffle_enable()
    seen = []
    for _ in range(len(pl.tracks)):
        seen.append(pl.next_track())
    assert sorted(seen) == list("abcdef")
    assert len(set(seen)) == len(seen)


def test_playlist_reports_its_tracks_through_resolve(tmp_path):
    """resolve_tracks must hand back plain paths, never a Playlist object."""
    (tmp_path / "one.mp3").write_bytes(b"\x00")
    pl = tmp_path / "list.txt"
    pl.write_text("one.mp3\n", encoding="utf-8")

    tracks = playlist.resolve_tracks([], str(pl))
    assert isinstance(tracks, list)
    assert all(isinstance(t, str) and os.path.isabs(t) for t in tracks)
