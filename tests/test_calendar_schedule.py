"""Exercise event-end scheduling with the real feed parser and persisted caches."""
from test_agendas import agenda
from test_core import call, ics, event, NOW, epoch
import pytest


def finishing(uid='end', finish='20261105T004400Z'):
    return event(f'UID:{uid}\nDTSTART:20261105T004000Z\nDTEND:{finish}\nSUMMARY:Finishing event')


def test_each_source_refreshes_when_its_next_event_ends(host, tmp_path):
    r = agenda(host, tmp_path, [(0, ics(finishing()), NOW), (1, ics(finishing('second', '20261105T004500Z')), NOW)], persist=True)
    assert r['next_fetch'] == [NOW + 120, NOW + 180]
    assert not r['expire_before_network']


def test_background_refresh_still_runs_without_nearby_event_end(host, tmp_path):
    r = agenda(host, tmp_path, [(0, ics(''), NOW), (1, ics(finishing(finish='20261105T020000Z')), NOW)])
    assert r['next_fetch'] == [NOW + 900, NOW + 900]


@pytest.mark.parametrize('offset,expected', [(116, False), (117, True), (120, True), (86400, True)])
def test_expiry_redraw_precedes_network_and_accounts_for_panel_time(host, tmp_path, offset, expected):
    r = agenda(host, tmp_path, [(0, ics(finishing()), NOW), (1, ics(''), NOW)], persist=True, drawn_at=NOW, display_now=NOW + offset)
    assert r['expire_before_network'] is expected
    if offset >= 120:
        assert not r.get('events')


def test_ended_event_cannot_trigger_repeated_redraw_after_removal(host, tmp_path):
    r = agenda(host, tmp_path, [(0, ics(finishing()), NOW), (1, ics(''), NOW)], drawn_at=NOW + 120, display_now=NOW + 121)
    assert not r['expire_before_network']


def test_failed_event_end_fetch_keeps_backoff_but_removes_completed_event(host, tmp_path):
    later = finishing('later', '20261105T020000Z')
    r = agenda(host, tmp_path, [(0, ics(finishing()), NOW), (1, ics(later), NOW), (0, 'failed request', NOW + 120)], persist=True, drawn_at=NOW, display_now=NOW + 120)
    assert r['expire_before_network']
    assert r['next_fetch'] == [NOW + 120 + 900, NOW + 900]
    assert len(r['events']) == 1 and r['events'][0]['end'] == epoch('2026-11-05T02:00:00Z')


def test_success_after_end_advances_to_next_event_without_polling_loop(host, tmp_path):
    text = ics(finishing() + finishing('later', '20261105T004600Z'))
    r = agenda(host, tmp_path, [(0, text, NOW), (0, text, NOW + 120)], persist=True, display_now=NOW + 120)
    assert r['next_fetch'][0] == NOW + 240
    assert len(r['events']) == 1


def test_all_day_event_refreshes_at_midnight_during_quiet_hours(host, tmp_path):
    now = epoch('2026-11-06T07:55:00Z')  # 11:55 PM Pacific
    midnight = epoch('2026-11-06T08:00:00Z')
    day = event('UID:day\nDTSTART;VALUE=DATE:20261105\nDTEND;VALUE=DATE:20261106\nSUMMARY:All day')
    r = agenda(host, tmp_path, [(0, ics(day), now), (1, ics(''), now)], drawn_at=now, display_now=midnight)
    assert r['next_fetch'] == [midnight, now + 1800]
    assert r['expire_before_network'] and not r.get('events')


@pytest.mark.parametrize('option', ['clear_second', 'change_second', 'trains_only'])
def test_disabled_or_replaced_sources_do_not_request_expiry_redraw(host, tmp_path, option):
    r = agenda(host, tmp_path, [(0, ics(''), NOW), (1, ics(finishing()), NOW)], drawn_at=NOW, display_now=NOW + 120, **{option: True})
    assert not r['expire_before_network']


def test_event_ending_while_parse_completes_gets_prompt_followup(host, tmp_path):
    path = tmp_path / 'calendar.ics'
    path.write_text(ics(finishing(finish='20261105T004201Z')))
    r = call(host, tmp_path, 'agendas', {'updates': [{'source': 0, 'path': str(path), 'now': NOW, 'completed': NOW + 5}]})
    assert r['next_fetch'][0] == NOW + 6


def test_old_cached_events_expire_after_multiple_days_without_downloads(host, tmp_path):
    daily = event('UID:daily\nDTSTART:20261105T004000Z\nDURATION:PT10M\nRRULE:FREQ=DAILY;COUNT=7\nSUMMARY:Daily')
    now = NOW + 3 * 86400
    r = agenda(host, tmp_path, [(0, ics(daily), NOW), (1, ics(''), NOW)], persist=True, drawn_at=NOW, display_now=now)
    assert r['expire_before_network']
    assert len(r['events']) == 4 and all(e['end'] > now for e in r['events'])
