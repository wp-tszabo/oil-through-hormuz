"""Tests for the methodology.md section 99.13 bounded band-gate reversion
plumbing in scripts/refresh_estimate.py (backlog.md "NEW 2026-12-04 (87th
cycle) -- implement the band-gate v2 reversion rule in code").

These are detection-only tests: they check that the new staleness/
corroboration computation is correct and that it never changes gate_fires()'s
ON/OFF decision for this run (that decision is still, exactly as before
section 99.13, driven solely by signal_state["gate_active"]/["direction"]
plus the current phase/regime/horizon -- see gate_fires()'s docstring).

Run with: python -m pytest tests/test_band_gate_reversion.py -q
(or plain `python -I -m pytest ...` from the repo root).
"""

import datetime
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import refresh_estimate as re  # noqa: E402


def base_state(**overrides):
    state = {
        "gate_active": True,
        "direction": "declining",
        "reason": "test",
        "source_entries": [],
        "trigger_date": "2026-11-18",
        "reversion_threshold_days": 21,
        "corroboration_opposite_direction": True,
    }
    state.update(overrides)
    return state


# --------------------------------------------------------------------------
# reversion_days_stale / reversion_conditions_met
# --------------------------------------------------------------------------

def test_days_stale_matches_todays_real_value():
    # company-memory/signal-state.json as of the 88th cycle (2026-12-05):
    # trigger_date 2026-11-18, "today" 2026-12-05 -> 17 days stale, matching
    # the hand-counted prose in signal-state.json's "reason" field exactly.
    assert re.reversion_days_stale("2026-11-18", datetime.date(2026, 12, 5)) == 17


def test_days_stale_accepts_date_object_too():
    trigger = datetime.date(2026, 11, 18)
    assert re.reversion_days_stale(trigger, datetime.date(2026, 12, 5)) == 17


def test_conditions_not_met_when_under_threshold():
    # 17 days stale, threshold 21: condition 1 not met even though
    # corroboration (condition 2) is.
    stale, threshold_met, corroboration_met, both = re.reversion_conditions_met(
        base_state(), datetime.date(2026, 12, 5))
    assert stale == 17
    assert threshold_met is False
    assert corroboration_met is True
    assert both is False


def test_conditions_met_once_past_threshold_and_corroborated():
    # Same trigger/threshold, but a later "today" (2026-12-10 -> 22 days
    # stale, > 21) with corroboration still True: both conditions met.
    stale, threshold_met, corroboration_met, both = re.reversion_conditions_met(
        base_state(), datetime.date(2026, 12, 10))
    assert stale == 22
    assert threshold_met is True
    assert corroboration_met is True
    assert both is True


def test_conditions_not_met_without_corroboration():
    stale, threshold_met, corroboration_met, both = re.reversion_conditions_met(
        base_state(corroboration_opposite_direction=False), datetime.date(2026, 12, 10))
    assert threshold_met is True
    assert corroboration_met is False
    assert both is False


def test_missing_trigger_date_fails_toward_not_eligible():
    stale, threshold_met, corroboration_met, both = re.reversion_conditions_met(
        base_state(trigger_date=None), datetime.date(2026, 12, 10))
    assert stale is None
    assert threshold_met is False
    assert both is False


def test_missing_threshold_fails_toward_not_eligible():
    stale, threshold_met, corroboration_met, both = re.reversion_conditions_met(
        base_state(reversion_threshold_days=None), datetime.date(2026, 12, 10))
    assert threshold_met is False
    assert both is False


# --------------------------------------------------------------------------
# load_signal_state: new fields default safely for old-format files
# --------------------------------------------------------------------------

def test_load_signal_state_defaults_new_fields_when_absent(tmp_path):
    old_format = tmp_path / "signal-state.json"
    old_format.write_text(
        '{"gate_active": true, "direction": "declining", "reason": "x", "source_entries": []}')
    state = re.load_signal_state(str(old_format))
    assert state["trigger_date"] is None
    assert state["reversion_threshold_days"] is None
    assert state["corroboration_opposite_direction"] is False
    # Existing fields are untouched.
    assert state["gate_active"] is True
    assert state["direction"] == "declining"


def test_load_signal_state_missing_file_still_defaults_off(tmp_path):
    state = re.load_signal_state(str(tmp_path / "does-not-exist.json"))
    assert state["gate_active"] is False
    assert state["trigger_date"] is None


# --------------------------------------------------------------------------
# gate_fires: the ON/OFF decision is unchanged by the reversion check
# --------------------------------------------------------------------------

def test_gate_fires_unaffected_by_today_when_conditions_not_met(capsys):
    state = base_state()
    without_today = re.gate_fires(state, phase="rising", regime="disrupted", horizon=64)
    with_today = re.gate_fires(state, phase="rising", regime="disrupted", horizon=64,
                                today=datetime.date(2026, 12, 5))
    assert without_today is True
    assert with_today is True
    # No alert banner yet: 17 days stale, threshold is 21.
    out = capsys.readouterr().out
    assert "REVERSION ELIGIBLE" not in out


def test_gate_fires_still_true_but_loudly_alerts_once_conditions_met(capsys):
    # Reproduces today's exact real-world setup (methodology.md section
    # 99.13), but with "today" moved forward past the threshold. The gate's
    # ON/OFF decision must stay True -- only signal-state.json's hand-set
    # gate_active decides that -- while the console output loudly flags
    # that the CEO now has a reversion decision to make.
    state = base_state()
    result = re.gate_fires(state, phase="rising", regime="disrupted", horizon=64,
                            today=datetime.date(2026, 12, 10))
    assert result is True
    out = capsys.readouterr().out
    assert "REVERSION ELIGIBLE" in out
    assert "does NOT auto-revert" in out


def test_gate_fires_identical_to_pre_99_13_behaviour_for_historical_scenarios():
    # Scenarios mirroring recent committed cycles (site/data/hormuz.json's
    # band_gate: active=true, direction=declining, phase=rising,
    # regime=disrupted). gate_fires() must still return True for all of
    # them exactly as it did before the 99.13 plumbing was added, whether
    # or not `today`/the new fields are present at all.
    legacy_state = {"gate_active": True, "direction": "declining", "reason": "x",
                    "source_entries": []}
    assert re.gate_fires(legacy_state, "rising", "disrupted", 59) is True
    assert re.gate_fires(legacy_state, "rising", "disrupted", 64) is True
    assert re.gate_fires(legacy_state, "rising", "calm", 10) is False
    assert re.gate_fires(legacy_state, "declining", "disrupted", 64) is False
