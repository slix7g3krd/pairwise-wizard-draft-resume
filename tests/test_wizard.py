import pytest
import web.wizard as mod

CASES = [
    ("wzd_step_persist", (1,)),
    ("wzd_attach_renew", (1,)),
    ("wzd_tab_version", (1,)),
    ("wzd_leave_guard", (1,)),
    ("wzd_draft_naming", (1,)),
    ("wzd_restore_merge", (1,)),
    ("load_wizard", (1,)),
    ("build_wizard", (1,)),
    ("render_wizard", (1,)),
    ("validate_wizard", (1,)),
    ("metrics_wizard", (1,)),
    ("audit_wizard", (1,)),
    ("fallback_wizard", (1,)),
    ("determinism_wizard", (1,)),
    ("replay_wizard", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
