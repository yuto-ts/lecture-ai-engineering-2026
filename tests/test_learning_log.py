"""第3回 宿題（実装）: 学習ログの保存と、保存前の確認のテスト（LLMもAPIキーも使わない）。"""

import json

import pytest
from pydantic_ai import DeferredToolRequests
from pydantic_ai.messages import ToolReturnPart
from pydantic_ai.models.test import TestModel

from app import tools
from app.agent import agent, run_with_approval


@pytest.fixture
def log_dir(tmp_path, monkeypatch):
    path = tmp_path / "learning_log"
    monkeypatch.setattr(tools, "LEARNING_LOG_DIR", path)
    return path


def _model():
    return TestModel(call_tools=["save_learning_log"])


def _returns(result):
    return [p.content for m in result.all_messages() for p in m.parts if isinstance(p, ToolReturnPart)]


def test_run_stops_before_saving(log_dir):
    result = agent.run_sync("記録して", model=_model())
    assert isinstance(result.output, DeferredToolRequests)
    assert [c.tool_name for c in result.output.approvals] == ["save_learning_log"]
    assert not log_dir.exists()


def test_saved_after_approval(log_dir, monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "y")
    result = run_with_approval(agent, "記録して", _model())
    assert isinstance(result.output, str)
    assert len(list(log_dir.glob("*.md"))) == 1
    assert "保存しました" in _returns(result)[0]


@pytest.mark.parametrize("answer", ["n", "", "はい？"])
def test_not_saved_when_denied(log_dir, monkeypatch, answer):
    monkeypatch.setattr("builtins.input", lambda _: answer)
    result = run_with_approval(agent, "記録して", _model())
    assert isinstance(result.output, str)
    assert not log_dir.exists()
    assert "利用者が断った" in _returns(result)[0]


def test_not_saved_without_input(log_dir, monkeypatch):
    def no_input(_):
        raise EOFError

    monkeypatch.setattr("builtins.input", no_input)
    run_with_approval(agent, "記録して", _model())
    assert not log_dir.exists()


def test_log_is_appended_and_stays_in_folder(log_dir):
    tools.save_learning_log("../../外", "1件目")
    tools.save_learning_log("LoRA", "2件目")
    files = [p for p in log_dir.parent.rglob("*") if p.is_file()]
    assert len(files) == 1 and files[0].parent == log_dir
    text = files[0].read_text(encoding="utf-8")
    assert "1件目" in text and "2件目" in text


def test_empty_log_is_rejected(log_dir):
    assert "保存していません" in tools.save_learning_log(" ", "内容")
    assert not log_dir.exists()


def test_make_quiz():
    quiz = json.loads(tools.make_quiz(2))
    entry = next(e for e in tools.load_glossary() if e["definition"] == quiz["answer"])
    assert entry["lecture"] == 2 and entry["term"] in quiz["question"]
    assert "用語はありません" in tools.make_quiz(0)
