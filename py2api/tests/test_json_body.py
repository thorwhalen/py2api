"""The arguments of a request come from its URL and, if it has one, its JSON body."""

import pytest

from py2api.py2rest.input_trans import InputTrans

flask = pytest.importorskip("flask")


def _call_args(**request):
    with flask.Flask(__name__).test_request_context("/?attr=greet&user=me", **request):
        return InputTrans()(flask.request)


@pytest.mark.parametrize(
    "request_kwargs",
    [
        {},
        {"method": "POST"},
        {"method": "POST", "data": {"field": "of a form"}},
        {"method": "POST", "data": "plain", "content_type": "text/plain"},
        {"content_type": "application/json"},
    ],
)
def test_a_request_without_a_json_body(request_kwargs):
    assert _call_args(**request_kwargs) == ("greet", {"user": "me"})


def test_a_request_with_a_json_body():
    expected = ("greet", {"user": "me", "n": 2})
    assert _call_args(method="POST", json={"n": 2, "user": "json"}) == expected


def test_the_arguments_of_a_request_do_not_reach_the_next():
    input_trans = InputTrans(dflt_spec={"greet": {"user": "default"}})
    app = flask.Flask(__name__)
    with app.test_request_context("/?attr=greet", method="POST", json={"n": 2}):
        assert input_trans(flask.request) == ("greet", {"user": "default", "n": 2})
    with app.test_request_context("/?attr=greet"):
        assert input_trans(flask.request) == ("greet", {"user": "default"})


def test_a_malformed_json_body_is_still_refused():
    from werkzeug.exceptions import BadRequest

    with pytest.raises(BadRequest):
        _call_args(method="POST", data="{", content_type="application/json")
